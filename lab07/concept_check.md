# Lab 7: Multi-Agent Systems: Orchestration, Roles and Handoffs: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give two good reasons and one bad reason to split a system into multiple agents.

_Your answer:_Good reasons: the parts need different tools or data (venues vs caterers), and different expertise or permissions, e.g. only one agent may commit money. Bad reason: "more agents = smarter". It adds messages, cost, latency and new ways to fail.


## Q2. Which performative should the Venue Agent use when no venue fits the budget? Why not `failure`?

_Your answer:_refuse, because the Venue Agent checked and decided it cannot meet the request as given. failure means it tried and something broke, e.g. the venue file wouldn't load. The difference tells the orchestrator what to do: a refuse can be re-planned by relaxing a constraint; a failure needs fixing. My log shows a refuse with cause: budget followed by a new request at GHS 7,700.


## Q3. What does an A2A agent card contain, and what classical idea does it replace?

_Your answer:_The agent's name, description, skills, inputs and outputs, and how to reach it. It replaces FIPA's directory facilitator.


## Q4. What context must the Venue Agent pass to the Catering Agent in the handoff?

_Your answer:_The chosen venue, its capacity, its constraints (e.g. "no open flames indoors", end time), whether it has a kitchen, the headcount and the remaining budget. Without the constraints the Catering Agent could choose Chef Kwame's open-flame grill for an indoor hall.

