# Lab 6: Prometheus System Specification for AI Agents: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Name the three Prometheus phases and one artefact from each.

_Your answer:_Three Prometheus phases, one artefact each**
- System specification: the goal hierarchy (also scenarios and interface tables).
- Architectural design: the agent types and how they interact (interaction diagrams).
- Detailed design: the plans and capabilities inside each agent.


## Q2. Rewrite "Booking screen" as a goal.

_Your answer:_ "Booking screen" as a goal**
"Patient has a confirmed appointment." A goal is an outcome, not a screen. The screen is just one way to reach it; my agent reaches it by chat with no screen at all.



## Q3. Which question do you ask to move down a goal hierarchy, and which to move up?

_Your answer:_Moving through the hierarchy**
Down: "How will this be achieved?" Up: "Why is this needed?" Asking "why?" of G33 (Staff are alerted to emergencies) shows it exists because the agent's actuators can only send messages, so a human must follow up.


## Q4. Why must "patient mentions chest pain" appear as a scenario, not just a rule in the prompt?

_Your answer:_Why chest pain is a scenario, not just a prompt rule**
A prompt rule can be ignored, misread or missed in a long chat. Writing it as a scenario forces each step to be designed: a red-flag check in code, an emergency message, a staff alert and a stop to the booking. Its variations (Twi wording, symptoms of another person, patient insists) become test cases. Writing it out also exposed a real gap: the staff alert needed a patient id, but in an emergency the patient is never identified, so I changed it to the chat id.

