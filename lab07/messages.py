import json
import uuid
from datetime import datetime
from pathlib import Path

PERFORMATIVES = {"request", "inform", "propose", "accept", "refuse", "failure"}
LOG = Path(__file__).parent / "evidence" / "messages.jsonl"


def new_conversation():
    return "conv-" + uuid.uuid4().hex[:8]


def make_message(sender, receiver, performative, content, conversation_id):
    if performative not in PERFORMATIVES:
        raise ValueError(f"Unknown performative '{performative}'")
    return {"time": datetime.now().isoformat(timespec="seconds"), "sender": sender,
            "receiver": receiver, "performative": performative,
            "content": content, "conversation_id": conversation_id}


def log_message(msg):
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("a", encoding="utf-8") as log:
        log.write(json.dumps(msg) + "\n")
    return msg


if __name__ == "__main__":
    conv = new_conversation()
    log_message(make_message("orchestrator", "venue_agent", "request",
                             {"task": "find a venue", "guests": 80}, conv))
    last = LOG.read_text(encoding="utf-8").splitlines()[-1]
    print("Logged:", last)
    print("Valid JSON:", isinstance(json.loads(last), dict))