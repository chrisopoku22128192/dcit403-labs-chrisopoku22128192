import os
import sys
import csv
import time
import random
from datetime import date, timedelta
from pathlib import Path
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver

HERE = Path(__file__).parent
EVIDENCE = HERE / "evidence"
ORDERS = {row["order_id"]: row for row in csv.DictReader(open(HERE / "data" / "orders.csv", encoding="utf-8"))}
# The sample orders are dated relative to when the Codespace was built, so the real date
# would put every order outside the window. "Today" is two days after the newest order.
TODAY = date.fromisoformat(os.getenv("REFUND_TODAY") or
                           str(max(date.fromisoformat(o["order_date"]) for o in ORDERS.values()) + timedelta(days=2)))
WINDOW_DAYS = 14
APPROVAL_LIMIT = 300
SHOP_FAULT = ("damaged", "wrong item", "not delivered")
FAIL_RATE = 0.4
LEDGER = {}
TRACE = []


def log(line):
    print(line)
    TRACE.append(line)


class Refund(TypedDict, total=False):
    order_id: str
    reason: str
    order: dict
    amount: float
    decision: str
    payment: dict
    outcome: str
    reply: str


# ---------- Step 1: permanent failures end with an explanation, no retry ----------

def find_order(state: Refund):
    order = ORDERS.get(state["order_id"])
    if order is None:
        log(f"find_order: {state['order_id']} not found (permanent: no retry)")
        return {"outcome": "not_found",
                "reply": f"We could not find order {state['order_id']}. Please check the ID on your receipt and try again."}
    log(f"find_order: {order['order_id']} {order['item']}, ordered {order['order_date']}")
    return {"order": order}


def check_policy(state: Refund):
    order = state["order"]
    age = (TODAY - date.fromisoformat(order["order_date"])).days
    if order["refunded"] == "yes":
        log("check_policy: already refunded (permanent: no retry)")
        return {"outcome": "denied", "reply": f"Order {order['order_id']} has already been refunded, so we cannot refund it again."}
    if age > WINDOW_DAYS:
        log(f"check_policy: {age} days old, window is {WINDOW_DAYS} (permanent: no retry)")
        return {"outcome": "denied",
                "reply": (f"Order {order['order_id']} was placed {age} days ago. Refunds are only possible within "
                          f"{WINDOW_DAYS} days, so we cannot refund it.")}
    log(f"check_policy: {age} days old, not refunded: allowed")
    return {}


def compute_amount(state: Refund):
    order = state["order"]
    amount = float(order["item_price_ghs"])
    if state["reason"].lower() in SHOP_FAULT:
        amount += float(order["delivery_ghs"])
        log(f"compute_amount: GHS {amount:.2f} (item + delivery, shop's fault: {state['reason']})")
    else:
        log(f"compute_amount: GHS {amount:.2f} (item only, reason: {state['reason']})")
    return {"amount": amount}


# ---------- Step 2: human approval ----------

def approval(state: Refund):
    log(f"approval: GHS {state['amount']:.2f} is above GHS {APPROVAL_LIMIT}; pausing for a manager")
    decision = interrupt({"order_id": state["order_id"], "amount": state["amount"], "reason": state["reason"],
                          "question": "Approve this refund? (approve/reject)"})
    decision = str(decision).strip().lower()
    log(f"approval: manager decided '{decision}'")
    return {"decision": decision}


def rejected(state: Refund):
    return {"outcome": "rejected",
            "reply": (f"After review, a manager did not approve the GHS {state['amount']:.2f} refund for order "
                      f"{state['order_id']}. Please contact us if you would like to discuss it.")}


# ---------- Step 3: retries with backoff, idempotency and a fallback ----------

def pay(order_id, amount, fail_rate):
    """Simulated mobile money. The order ID is the idempotency key: a repeated call
    for an order that was already paid returns the first transaction, never a second payment."""
    if order_id in LEDGER:
        return {"ok": True, "txn": LEDGER[order_id], "note": "already paid: no second payment"}
    if random.random() < fail_rate:
        if random.random() < 0.5 and fail_rate < 1:
            LEDGER[order_id] = f"TXN-{order_id}"
            return {"ok": False, "error": "timeout (money sent, reply lost)"}
        return {"ok": False, "error": "timeout"}
    LEDGER[order_id] = f"TXN-{order_id}"
    return {"ok": True, "txn": LEDGER[order_id]}


def payment(state: Refund):
    wait = 1
    for attempt in range(1, 4):
        result = pay(state["order_id"], state["amount"], FAIL_RATE)
        log(f"payment: attempt {attempt}: {result}")
        if result["ok"]:
            return {"payment": result}
        if attempt < 3:
            log(f"payment: transient failure, waiting {wait}s")
            time.sleep(wait)
            wait *= 2
    log("payment: 3 attempts failed: plan exhausted, switching to the manual fallback")
    return {"payment": {"ok": False}}


def paid(state: Refund):
    return {"outcome": "paid",
            "reply": (f"Your refund of GHS {state['amount']:.2f} for order {state['order_id']} has been sent to your "
                      f"mobile money wallet (ref {state['payment']['txn']}).")}


def manual_fallback(state: Refund):
    ref = f"MR-{state['order_id']}"
    path = EVIDENCE / "manual_refunds.csv"
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if new:
            writer.writerow(["reference", "order_id", "amount_ghs", "reason", "recorded_on"])
        writer.writerow([ref, state["order_id"], f"{state['amount']:.2f}", state["reason"], TODAY.isoformat()])
    log(f"manual_fallback: recorded {ref} in evidence/manual_refunds.csv")
    return {"outcome": "manual",
            "reply": (f"Our mobile money service is not responding, so your GHS {state['amount']:.2f} refund for order "
                      f"{state['order_id']} will be processed manually within 2 working days (ref {ref}).")}


def build():
    g = StateGraph(Refund)
    for name, fn in [("find_order", find_order), ("check_policy", check_policy), ("compute_amount", compute_amount),
                     ("approval", approval), ("rejected", rejected), ("payment", payment),
                     ("paid", paid), ("manual_fallback", manual_fallback)]:
        g.add_node(name, fn)
    g.set_entry_point("find_order")
    g.add_conditional_edges("find_order", lambda s: END if s.get("outcome") else "check_policy")
    g.add_conditional_edges("check_policy", lambda s: END if s.get("outcome") else "compute_amount")
    g.add_conditional_edges("compute_amount", lambda s: "approval" if s["amount"] > APPROVAL_LIMIT else "payment")
    g.add_conditional_edges("approval", lambda s: "payment" if s["decision"] == "approve" else "rejected")
    g.add_conditional_edges("payment", lambda s: "paid" if s["payment"]["ok"] else "manual_fallback")
    for name in ("rejected", "paid", "manual_fallback"):
        g.add_edge(name, END)
    return g.compile(checkpointer=InMemorySaver())


APP = build()


def run_case(number, label, order_id, reason, decision=None, fail_rate=0.4):
    global FAIL_RATE
    FAIL_RATE = fail_rate
    TRACE.clear()
    config = {"configurable": {"thread_id": f"refund-{order_id}-{number}"}}
    log(f"=== Case {number}: {label} | order {order_id}, reason '{reason}' | today {TODAY} ===")
    result = APP.invoke({"order_id": order_id, "reason": reason}, config)
    if "__interrupt__" in result:
        log(f"PAUSED, waiting for a manager: {result['__interrupt__'][0].value}")
        log(f"(manager answers '{decision}')")
        result = APP.invoke(Command(resume=decision), config)
    log(f"OUTCOME: {result['outcome']}")
    log(f"REPLY TO CUSTOMER: {result['reply']}")
    EVIDENCE.mkdir(exist_ok=True)
    (EVIDENCE / f"trace_{number}_{label.replace(' ', '_')}.txt").write_text("\n".join(TRACE) + "\n", encoding="utf-8")
    print()
    return result


def idempotency_check():
    TRACE.clear()
    log("=== Idempotency check: the same refund sent twice ===")
    log(f"first call:  {pay('KM1008', 105.0, 0)}")
    log(f"second call: {pay('KM1008', 105.0, 0)}")
    log(f"ledger entries for KM1008: {sum(1 for key in LEDGER if key == 'KM1008')}")
    (EVIDENCE / "idempotency_check.txt").write_text("\n".join(TRACE) + "\n", encoding="utf-8")


CASES = {
    "step1": [("s1a", "invalid id", "KM9999", "damaged"), ("s1b", "out of window", "KM1004", "damaged"),
              ("s1c", "already refunded", "KM1006", "damaged")],
    "step2": [("s2a", "approve", "KM1042", "damaged", "approve"), ("s2b", "reject", "KM1005", "changed mind", "reject")],
    "all": [(1, "small refund", "KM1001", "damaged"),
            (2, "large approved", "KM1042", "damaged", "approve"),
            (3, "large rejected", "KM1005", "changed mind", "reject"),
            (4, "payment fails", "KM1003", "changed mind", None, 1.0),
            (5, "invalid order id", "KM9999", "damaged")],
}

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for case in CASES[which]:
        run_case(*case)
    if which == "all":
        idempotency_check()