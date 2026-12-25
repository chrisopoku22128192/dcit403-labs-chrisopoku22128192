import os
import re
import sys
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion, RateLimitError

load_dotenv()
MODEL = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-120b")
DATA = Path(__file__).parent / "data"
VENUES = json.loads((DATA / "venues.json").read_text())["venues"]
CATERERS = json.loads((DATA / "caterers.json").read_text())["caterers"]
CHEAPEST_PER_HEAD = min(c["price_per_head_ghs"] for c in CATERERS)


def llm_json(system, user, tries=4):
    for attempt in range(tries):
        try:
            resp = completion(model=MODEL, temperature=0,
                              messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
            text = resp.choices[0].message.content
            match = re.search(r"\{.*\}", text, re.S)
            return json.loads(match.group(0)) if match else {}
        except RateLimitError:
            time.sleep(15 * (attempt + 1))
        except json.JSONDecodeError:
            return {}
    return {}


def venue_options(guests, budget):
    """Tool: venues that fit the headcount, allow outside caterers and leave enough
    budget for the cheapest catering."""
    catering_floor = guests * CHEAPEST_PER_HEAD
    return [v for v in VENUES
            if v["capacity"] >= guests
            and "in-house catering only" not in v["constraints"]
            and v["cost_ghs"] + catering_floor <= budget]


def venue_agent(guests, budget):
    options = venue_options(guests, budget)
    if not options:
        big_enough = [v for v in VENUES if v["capacity"] >= guests and "in-house catering only" not in v["constraints"]]
        if not big_enough:
            return {"performative": "refuse", "cause": "capacity",
                    "reason": f"No venue that allows outside caterers seats {guests} guests."}
        return {"performative": "refuse", "cause": "budget",
                "reason": (f"No venue seats {guests} guests and leaves enough for catering within "
                           f"GHS {budget:,.0f} (catering needs at least GHS {guests * CHEAPEST_PER_HEAD:,.0f}).")}
    pick = llm_json(
        "You are the Venue Agent for a department dinner. Choose the best venue from the options. "
        "Prefer leaving budget for good food, enough capacity and fewer restrictions. "
        'Reply with JSON only: {"venue_id": "...", "reason": "one sentence"}',
        f"Guests: {guests}. Total budget for venue and catering: GHS {budget}.\nOptions:\n{json.dumps(options, indent=1)}")
    chosen = next((v for v in options if v["id"] == pick.get("venue_id")), None)
    if chosen is None:
        chosen, pick = options[0], {"reason": "Model reply was not a listed option; took the first valid venue."}
    return {"performative": "propose", "venue": chosen, "reason": pick.get("reason", "")}


def compatible(caterer, venue):
    rules = " ".join(venue["constraints"]).lower()
    outdoor = "outdoor" in rules or "courtyard" in venue["name"].lower() or "garden" in venue["name"].lower()
    for need in caterer["needs"]:
        if need == "open-flame cooking on site" and "open-flame cooking allowed" not in rules:
            return False
        if need == "kitchen access" and not venue["has_kitchen"]:
            return False
        if need == "outdoor space" and not outdoor:
            return False
    return True


def catering_options(handoff):
    """Tool: caterer packages that suit the venue handed off, the headcount and the remaining budget."""
    guests, money, venue = handoff["guests"], handoff["remaining_budget"], handoff["venue"]
    rows = []
    for c in CATERERS:
        if c["min_guests"] > guests or not compatible(c, venue):
            continue
        for package, extra in [("standard", 0), ("premium", c["premium_extra_per_head_ghs"])]:
            total = guests * (c["price_per_head_ghs"] + extra)
            if total <= money:
                rows.append({"caterer_id": c["id"], "caterer": c["name"], "package": package,
                             "menu": c["packages"][package], "total_ghs": total, "dietary": c["dietary"]})
    return rows


def catering_agent(handoff):
    options = catering_options(handoff)
    if not options:
        return {"performative": "refuse", "cause": "budget",
                "reason": f"No caterer suits {handoff['venue']['name']} within GHS {handoff['remaining_budget']:,.0f}."}
    pick = llm_json(
        "You are the Catering Agent for a department dinner. Choose one caterer package from the options. "
        "It must suit the venue constraints you were given. Prefer variety and dietary options within budget. "
        'Reply with JSON only: {"caterer_id": "...", "package": "standard or premium", "reason": "one sentence"}',
        f"Handoff from the Venue Agent:\n{json.dumps(handoff, indent=1)}\nOptions:\n{json.dumps(options, indent=1)}")
    chosen = next((o for o in options if o["caterer_id"] == pick.get("caterer_id")
                   and o["package"] == pick.get("package")), None)
    if chosen is None:
        chosen, pick = options[0], {"reason": "Model reply was not a listed option; took the first valid package."}
    return {"performative": "propose", "catering": chosen, "reason": pick.get("reason", "")}


if __name__ == "__main__":
    guests = int(sys.argv[1]) if len(sys.argv) > 1 else 80
    budget = float(sys.argv[2]) if len(sys.argv) > 2 else 20000
    venue = venue_agent(guests, budget)
    print("Venue Agent:", json.dumps(venue, indent=1))
    if venue["performative"] == "propose":
        v = venue["venue"]
        handoff = {"venue": v, "guests": guests, "remaining_budget": budget - v["cost_ghs"]}
        print("\nCatering Agent:", json.dumps(catering_agent(handoff), indent=1))