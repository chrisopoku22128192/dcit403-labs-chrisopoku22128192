import sys
import json
from typing import TypedDict
from langgraph.graph import StateGraph, END
from workers import llm_json, venue_agent, catering_agent
from messages import make_message, log_message, new_conversation

MAX_RELAXATIONS = 3
ROUTER_RULES = ("You are the orchestrator planning a department dinner. Workers: 'venue' finds a venue; "
                "'catering' chooses food and needs a venue first. Pick the next step from the state. "
                'Reply with JSON only: {"next": "venue"} or {"next": "catering"} or {"next": "finish"}')


class Plan(TypedDict, total=False):
    conv: str
    guests: int
    budget: float
    original_budget: float
    venue: dict
    handoff: dict
    catering: dict
    status: str
    relaxations: int
    relaxed_note: str
    refuse_cause: str
    next: str


def send(state, sender, receiver, performative, content):
    msg = log_message(make_message(sender, receiver, performative, content, state["conv"]))
    print(f"  {sender} -> {receiver} [{performative}] {json.dumps(content)[:150]}")
    return msg


def orchestrator(state: Plan):
    if state.get("status") in ("venue_refused", "catering_refused"):
        if state.get("refuse_cause") == "capacity":
            send(state, "orchestrator", "user", "failure",
                 {"reason": "Headcount is larger than any usable venue. More money cannot fix this; "
                            "a person must cut the guest list or split the event."})
            return {"next": "finish", "status": "failed"}
        if state.get("relaxations", 0) >= MAX_RELAXATIONS:
            send(state, "orchestrator", "user", "failure",
                 {"reason": f"Still no plan after {MAX_RELAXATIONS} budget increases."})
            return {"next": "finish", "status": "failed"}
        old = state["budget"]
        new = round(old * 1.10)
        note = f"budget raised 10% from GHS {old:,.0f} to GHS {new:,.0f} after a refuse"
        print(f"  orchestrator re-plans: {note}")
        return {"budget": new, "relaxations": state.get("relaxations", 0) + 1, "relaxed_note": note,
                "status": "relaxed", "venue": {}, "handoff": {}, "next": "venue"}
    summary = {"venue_chosen": bool(state.get("venue")), "catering_chosen": bool(state.get("catering"))}
    choice = llm_json(ROUTER_RULES, json.dumps(summary)).get("next")
    allowed = "venue" if not state.get("venue") else "catering" if not state.get("catering") else "finish"
    if choice != allowed:
        print(f"  orchestrator: model chose {choice!r}, state requires {allowed!r}")
        choice = allowed
    return {"next": choice}


def venue_node(state: Plan):
    request = {"task": "propose a venue", "guests": state["guests"], "total_budget_ghs": state["budget"]}
    if state.get("relaxed_note"):
        request["relaxed"] = state["relaxed_note"]
    send(state, "orchestrator", "venue_agent", "request", request)
    result = venue_agent(state["guests"], state["budget"])
    if result["performative"] == "refuse":
        send(state, "venue_agent", "orchestrator", "refuse", {"reason": result["reason"], "cause": result["cause"]})
        return {"status": "venue_refused", "refuse_cause": result["cause"]}
    venue = result["venue"]
    send(state, "venue_agent", "orchestrator", "propose",
         {"venue": venue["name"], "cost_ghs": venue["cost_ghs"], "reason": result["reason"]})
    send(state, "orchestrator", "venue_agent", "accept", {"venue": venue["name"]})
    handoff = {"venue": venue, "guests": state["guests"], "remaining_budget": state["budget"] - venue["cost_ghs"]}
    send(state, "venue_agent", "catering_agent", "inform",
         {"handoff": "venue decided", "venue": venue["name"], "capacity": venue["capacity"],
          "constraints": venue["constraints"], "has_kitchen": venue["has_kitchen"],
          "guests": state["guests"], "remaining_budget_ghs": handoff["remaining_budget"]})
    return {"venue": venue, "handoff": handoff, "status": "venue_ok"}


def catering_node(state: Plan):
    send(state, "orchestrator", "catering_agent", "request",
         {"task": "propose a menu using the venue handoff", "guests": state["guests"]})
    result = catering_agent(state["handoff"])
    if result["performative"] == "refuse":
        send(state, "catering_agent", "orchestrator", "refuse", {"reason": result["reason"], "cause": result["cause"]})
        return {"status": "catering_refused", "refuse_cause": result["cause"]}
    food = result["catering"]
    send(state, "catering_agent", "orchestrator", "propose",
         {"caterer": food["caterer"], "package": food["package"], "total_ghs": food["total_ghs"],
          "reason": result["reason"]})
    send(state, "orchestrator", "catering_agent", "accept", {"caterer": food["caterer"], "package": food["package"]})
    return {"catering": food, "status": "catering_ok"}


def build():
    graph = StateGraph(Plan)
    graph.add_node("orchestrator", orchestrator)
    graph.add_node("venue", venue_node)
    graph.add_node("catering", catering_node)
    graph.set_entry_point("orchestrator")
    graph.add_conditional_edges("orchestrator", lambda s: s["next"],
                                {"venue": "venue", "catering": "catering", "finish": END})
    graph.add_edge("venue", "orchestrator")
    graph.add_edge("catering", "orchestrator")
    return graph.compile()


def plan_dinner(guests=80, budget=20000):
    state = {"conv": new_conversation(), "guests": guests, "budget": budget,
             "original_budget": budget, "relaxations": 0}
    print(f"Conversation {state['conv']}: {guests} guests, budget GHS {budget:,.0f}\n")
    final = build().invoke(state)
    if final.get("status") == "failed":
        print("\nNo plan: see the failure message above.")
        return final
    total = final["venue"]["cost_ghs"] + final["catering"]["total_ghs"]
    print(f"\nPlan: {final['venue']['name']} (GHS {final['venue']['cost_ghs']:,}) + "
          f"{final['catering']['caterer']} {final['catering']['package']} (GHS {final['catering']['total_ghs']:,})")
    print(f"Total GHS {total:,} of GHS {final['budget']:,.0f} budget"
          + (f" (relaxed from GHS {final['original_budget']:,.0f})" if final["relaxations"] else "")
          + (": within budget" if total <= final["budget"] else ": OVER BUDGET"))
    return final


if __name__ == "__main__":
    plan_dinner(int(sys.argv[1]) if len(sys.argv) > 1 else 80,
                float(sys.argv[2]) if len(sys.argv) > 2 else 20000)