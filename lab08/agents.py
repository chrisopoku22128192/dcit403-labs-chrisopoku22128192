import os
import re
import sys
import json
import time
from collections import deque
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion, RateLimitError

load_dotenv()
MODEL = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-120b")
LOG = Path(__file__).parent / "evidence" / "messages.jsonl"

MENU = {"jollof with chicken": {"price_ghs": 45, "base_minutes": 15},
        "waakye": {"price_ghs": 35, "base_minutes": 10},
        "banku and tilapia": {"price_ghs": 60, "base_minutes": 25},
        "fried rice": {"price_ghs": 40, "base_minutes": 15}}
STOCK = {"jollof with chicken": 20, "waakye": 0, "banku and tilapia": 6, "fried rice": 12}
MAX_RIDER_TRIES = 3


class Bus:
    """In-memory message bus: a queue of messages delivered one at a time."""

    def __init__(self):
        self.queue = deque()
        self.agents = {}

    def register(self, agent):
        self.agents[agent.name] = agent

    def send(self, sender, receiver, performative, content, conversation_id):
        msg = {"sender": sender, "receiver": receiver, "performative": performative,
               "content": content, "conversation_id": conversation_id}
        LOG.parent.mkdir(exist_ok=True)
        with LOG.open("a", encoding="utf-8") as log:
            log.write(json.dumps(msg) + "\n")
        print(f"  {sender} -> {receiver} [{performative}] {json.dumps(content)}")
        self.queue.append(msg)

    def run(self):
        while self.queue:
            msg = self.queue.popleft()
            agent = self.agents.get(msg["receiver"])
            if agent:
                agent.handle(msg)


class Agent:
    def __init__(self, name, bus):
        self.name = name
        self.bus = bus
        bus.register(self)

    def send(self, receiver, performative, content, conversation_id):
        self.bus.send(self.name, receiver, performative, content, conversation_id)


class OrderAgent(Agent):
    def __init__(self, bus):
        super().__init__("order_agent", bus)
        self.orders = {}

    def handle(self, msg):
        conv, content, kind = msg["conversation_id"], msg["content"], msg["performative"]
        if kind == "request" and msg["sender"] == "customer":
            item, qty = content["item"], content["qty"]
            if item not in MENU:
                self.send("customer", "refuse", {"reason": f"{item} is not on the menu"}, conv)
                return
            if STOCK[item] < qty:
                other = next(name for name, left in STOCK.items() if left >= qty and name != item)
                self.send("customer", "refuse", {"reason": f"{item} is sold out", "suggest": other}, conv)
                return
            STOCK[item] -= qty
            self.orders[conv] = {"order_id": conv, "item": item, "qty": qty,
                                 "total_ghs": qty * MENU[item]["price_ghs"]}
            self.send("kitchen_agent", "request", {"task": "prepare", **self.orders[conv]}, conv)
        elif kind == "inform" and msg["sender"] == "kitchen_agent":
            order = self.orders[conv]
            self.send("customer", "inform", {"order": conv, "status": "confirmed",
                                             "ready_in_min": content["minutes"], "total_ghs": order["total_ghs"]}, conv)
        elif kind == "failure" and msg["sender"] == "dispatch_agent":
            self.send("customer", "inform", {"order": conv, "status": "delivery delayed",
                                             "offer": "pick up at the chop bar"}, conv)


class KitchenAgent(Agent):
    def __init__(self, bus):
        super().__init__("kitchen_agent", bus)
        self.queue_size = 0

    def estimate_minutes(self, order):
        base = MENU[order["item"]]["base_minutes"]
        fallback = base + 5 * self.queue_size
        prompt = (f"A chop bar kitchen must prepare {order['qty']} x {order['item']}. "
                  f"One portion takes about {base} minutes. {self.queue_size} other orders are cooking. "
                  'Estimate the minutes until this order is ready. Reply with JSON only: {"minutes": integer}')
        for attempt in range(4):
            try:
                resp = completion(model=MODEL, temperature=0, messages=[{"role": "user", "content": prompt}])
                match = re.search(r"\{.*\}", resp.choices[0].message.content, re.S)
                minutes = int(json.loads(match.group(0))["minutes"]) if match else 0
                return minutes if 5 <= minutes <= 90 else fallback
            except RateLimitError:
                time.sleep(15 * (attempt + 1))
            except (ValueError, KeyError, TypeError, json.JSONDecodeError):
                return fallback
        return fallback

    def handle(self, msg):
        conv = msg["conversation_id"]
        if msg["performative"] == "request" and msg["content"].get("task") == "prepare":
            minutes = self.estimate_minutes(msg["content"])
            self.queue_size += 1
            self.send("order_agent", "inform", {"order": conv, "minutes": minutes}, conv)
            self.send("dispatch_agent", "request", {"task": "assign rider", "order": conv,
                                                    "ready_in_min": minutes}, conv)


class DispatchAgent(Agent):
    def __init__(self, bus, riders):
        super().__init__("dispatch_agent", bus)
        self.riders = riders
        self.tries = {}

    def ask_next_rider(self, conv):
        attempt = self.tries[conv]
        if attempt >= min(MAX_RIDER_TRIES, len(self.riders)):
            self.send("order_agent", "failure", {"order": conv, "reason": f"no rider free after {attempt} tries"}, conv)
            return
        self.tries[conv] += 1
        self.send(self.riders[attempt], "request", {"task": "pick up", "order": conv}, conv)

    def handle(self, msg):
        conv, kind = msg["conversation_id"], msg["performative"]
        if kind == "request" and msg["sender"] == "kitchen_agent":
            self.tries[conv] = 0
            self.ask_next_rider(conv)
        elif kind == "accept":
            self.send("customer", "inform", {"order": conv, "status": "rider on the way",
                                             "rider": msg["sender"]}, conv)
        elif kind == "refuse":
            self.ask_next_rider(conv)


class RiderAgent(Agent):
    def __init__(self, bus, name, free=True):
        super().__init__(name, bus)
        self.free = free

    def handle(self, msg):
        conv = msg["conversation_id"]
        if self.free:
            self.free = False
            self.send("dispatch_agent", "accept", {"order": conv}, conv)
        else:
            self.send("dispatch_agent", "refuse", {"order": conv, "reason": "busy"}, conv)


def main():
    LOG.unlink(missing_ok=True)
    bus = Bus()
    OrderAgent(bus)
    KitchenAgent(bus)
    riders = [RiderAgent(bus, "rider_kofi"), RiderAgent(bus, "rider_yaw"), RiderAgent(bus, "rider_abena")]
    DispatchAgent(bus, [r.name for r in riders])

    scenarios = [("order-001", "jollof with chicken", 2, "success"),
                 ("order-002", "waakye", 2, "item sold out"),
                 ("order-003", "banku and tilapia", 1, "no rider free")]
    for conv, item, qty, label in scenarios:
        if label == "no rider free":
            for rider in riders:
                rider.free = False
        print(f"\n{conv} ({label}): {qty} x {item}")
        bus.send("customer", "order_agent", "request", {"item": item, "qty": qty}, conv)
        bus.run()
    print(f"\nLogged to {LOG}")


if __name__ == "__main__":
    main()