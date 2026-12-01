import os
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


SAMPLES = [
    "I was charged twice for my 20GB bundle this month. Please refund me.",
    "My internet has been off since Monday in East Legon. I work from home!",
    "I forgot my password and can't log in to the NetLink app.",
]


if __name__ == "__main__":
    for c in SAMPLES:
        s = {"complaint": c}
        print(c)
        print("  category:", classify(s)["category"], "| sentiment:", sentiment(s)["sentiment"])