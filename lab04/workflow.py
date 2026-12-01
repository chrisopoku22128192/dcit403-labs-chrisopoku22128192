import os
import sys
import random
from datetime import date
from typing import TypedDict
from dotenv import load_dotenv
from litellm import completion
from langgraph.graph import StateGraph, START, END

load_dotenv()
MODEL = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-120b")
HERE = os.path.dirname(os.path.abspath(__file__))
USE_SKILL = False
WEAK_DRAFT = False
MAX_REVISIONS = 1


class State(TypedDict, total=False):
    complaint: str
    category: str
    sentiment: str
    team: str
    next_steps: str
    ticket: str
    reply: str
    verdict: str
    revisions: int


DASHES = dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"), "-")


def llm(system: str, user: str) -> str:
    r = completion(model=MODEL, temperature=0, messages=[
        {"role": "system", "content": system},
        {"role": "user", "content": user}])
    return (r.choices[0].message.content or "").strip().translate(DASHES)


def pick(text: str, labels: list[str], default: str) -> str:
    text = text.lower()
    for label in labels:
        if label in text:
            return label
    return default


CATEGORIES = ["billing", "network", "account", "other"]
SENTIMENTS = ["positive", "neutral", "negative", "angry"]


def classify(state: State) -> State:
    system = ("Classify a NetLink Ghana customer message into exactly one category:\n"
              "billing: charges, bills, payments, refunds, data bundles bought but not received\n"
              "network: slow internet, no connection, outages, poor signal, router problems\n"
              "account: login, password, SIM or account details, changing or closing an account\n"
              "other: anything else, including praise or general questions\n"
              "Reply with the category word only.")
    return {"category": pick(llm(system, state["complaint"]), CATEGORIES, "other")}


def sentiment(state: State) -> State:
    system = ("Label the customer's sentiment as exactly one of: positive, neutral, negative, angry. "
              "Use angry for insults, shouting or threats. Reply with the label only.")
    return {"sentiment": pick(llm(system, state["complaint"]), SENTIMENTS, "neutral")}


def make_ticket() -> str:
    return f"NL-{date.today().year}-{random.randint(0, 9999):04d}"


def billing(state: State) -> State:
    return {"team": "Billing", "ticket": make_ticket(),
            "next_steps": "The Billing team will check the charges and correct any error within 48 hours."}


def network(state: State) -> State:
    return {"team": "Network", "ticket": make_ticket(),
            "next_steps": "A Network engineer will check the line in the customer's area within 24 hours."}


def account(state: State) -> State:
    return {"team": "Account", "ticket": make_ticket(),
            "next_steps": "The Account team will verify the customer's identity and fix the account within 24 hours."}


def other(state: State) -> State:
    return {"team": "Customer Care", "ticket": make_ticket(),
            "next_steps": "Customer Care will review the message and respond within 2 working days."}


def read(path: str) -> str:
    full = os.path.join(HERE, path)
    if not os.path.exists(full):
        return ""
    with open(full) as f:
        return f.read()


def draft(state: State) -> State:
    if WEAK_DRAFT:
        system = "Write a one-sentence reply. Do not apologise and do not mention any ticket number."
    else:
        system = "You write replies to NetLink Ghana customer complaints. Use the case details given."
        if USE_SKILL:
            system += ("\n\nFollow this skill exactly:\n" + read("skills/complaint-reply/SKILL.md")
                       + "\n\nCompensation policy:\n" + read("skills/complaint-reply/references/policy.md"))
    user = (f"Complaint: {state['complaint']}\n"
            f"Category: {state['category']}\nSentiment: {state['sentiment']}\n"
            f"Team: {state['team']}\nTicket number: {state['ticket']}\n"
            f"Next step: {state['next_steps']}")
    return {"reply": llm(system, user), "revisions": 0}


def check(state: State) -> State:
    if state["ticket"] not in state["reply"]:
        return {"verdict": f"FAIL: the reply does not include the ticket number {state['ticket']}."}
    system = ("You check a customer-service reply. It must include (1) an apology or, for praise, a thank-you, "
              "(2) the ticket number, and (3) a next step with a timeframe. "
              "Answer PASS, or FAIL followed by a one-line reason.")
    result = llm(system, f"Ticket: {state['ticket']}\n\nReply:\n{state['reply']}")
    return {"verdict": "PASS" if result.upper().startswith("PASS") else result}


def revise(state: State) -> State:
    system = ("Revise this NetLink Ghana customer reply to fix the problem named. Keep it polite and short. "
              "It must include an apology, the ticket number and the next step with its timeframe.")
    user = (f"Problem: {state['verdict']}\nTicket number: {state['ticket']}\n"
            f"Next step: {state['next_steps']}\nComplaint: {state['complaint']}\n\nReply:\n{state['reply']}")
    return {"reply": llm(system, user), "revisions": state.get("revisions", 0) + 1}


def after_check(state: State) -> str:
    if state["verdict"].startswith("PASS"):
        return "done"
    if state.get("revisions", 0) < MAX_REVISIONS:
        return "revise"
    return "done"


def build():
    g = StateGraph(State)
    for name, fn in [("classify", classify), ("sentiment", sentiment), ("join", lambda s: {}),
                     ("billing", billing), ("network", network), ("account", account), ("other", other),
                     ("draft", draft), ("check", check), ("revise", revise)]:
        g.add_node(name, fn)
    g.add_edge(START, "classify")
    g.add_edge(START, "sentiment")
    g.add_edge(["classify", "sentiment"], "join")
    g.add_conditional_edges("join", lambda s: s["category"],
                            {"billing": "billing", "network": "network", "account": "account", "other": "other"})
    for team in ["billing", "network", "account", "other"]:
        g.add_edge(team, "draft")
    g.add_edge("draft", "check")
    g.add_conditional_edges("check", after_check, {"revise": "revise", "done": END})
    g.add_edge("revise", "check")
    return g.compile()


SAMPLES = [
    "I was charged twice for my 20GB bundle this month. Please refund me.",
    "My internet has been off since Monday in East Legon. I work from home!",
    "I forgot my password and can't log in to the NetLink app.",
]


def run(complaint: str) -> State:
    return build().invoke({"complaint": complaint})


if __name__ == "__main__":
    WEAK_DRAFT = "weak" in sys.argv
    app = build()
    samples = SAMPLES[:1] if WEAK_DRAFT else SAMPLES
    for c in samples:
        print("COMPLAINT:", c)
        out = {"complaint": c}
        for step in app.stream(out, stream_mode="updates"):
            for node, update in step.items():
                out.update(update or {})
                if node == "check":
                    print(f"  [check] {update['verdict']}")
                elif node in ("draft", "revise"):
                    print(f"  [{node}] {update['reply']}")
                elif update:
                    print(f"  [{node}] {update}")
        print(f"  FINAL: {out['verdict']} after {out['revisions']} revision(s)\n")
    mermaid = app.get_graph().draw_mermaid()
    os.makedirs(os.path.join(HERE, "evidence"), exist_ok=True)
    with open(os.path.join(HERE, "evidence", "graph.md"), "w") as f:
        f.write("```mermaid\n" + mermaid + "```\n")