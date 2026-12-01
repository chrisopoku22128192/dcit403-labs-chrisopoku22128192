import os
import random
from datetime import date
from typing import TypedDict
from dotenv import load_dotenv
from litellm import completion
from langgraph.graph import StateGraph, START, END

load_dotenv()
MODEL = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-120b")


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


def llm(system: str, user: str) -> str:
    r = completion(model=MODEL, temperature=0, messages=[
        {"role": "system", "content": system},
        {"role": "user", "content": user}])
    return (r.choices[0].message.content or "").strip()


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


def build():
    g = StateGraph(State)
    for name, fn in [("classify", classify), ("sentiment", sentiment), ("join", lambda s: {}),
                     ("billing", billing), ("network", network), ("account", account), ("other", other)]:
        g.add_node(name, fn)
    g.add_edge(START, "classify")
    g.add_edge(START, "sentiment")
    g.add_edge(["classify", "sentiment"], "join")
    g.add_conditional_edges("join", lambda s: s["category"],
                            {"billing": "billing", "network": "network", "account": "account", "other": "other"})
    for team in ["billing", "network", "account", "other"]:
        g.add_edge(team, END)
    return g.compile()


SAMPLES = [
    "I was charged twice for my 20GB bundle this month. Please refund me.",
    "My internet has been off since Monday in East Legon. I work from home!",
    "I forgot my password and can't log in to the NetLink app.",
]


if __name__ == "__main__":
    app = build()
    for c in SAMPLES:
        out = app.invoke({"complaint": c})
        print(c)
        print(f"  {out['category']} | {out['sentiment']} -> {out['team']} team, {out['ticket']}")
        print(f"  next: {out['next_steps']}")
    mermaid = app.get_graph().draw_mermaid()
    os.makedirs("evidence", exist_ok=True)
    with open("evidence/graph.md", "w") as f:
        f.write("```mermaid\n" + mermaid + "```\n")
    print("\n" + mermaid)