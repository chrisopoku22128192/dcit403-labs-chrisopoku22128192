# Lab 12: Deployment and Observability: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give one advantage and one disadvantage of Telegram compared with a web front-end for your problem owner.

_Your answer:_(KUAPA): Advantage: farmers already have a chat app on cheap phones, it works on low data, and nobody has to install or learn anything new. Disadvantage: a chat platform limits the interface (no forms, maps or galleries), and we depend on the platform's rules and API costs, especially WhatsApp's business API.


## Q2. What is the difference between a log and a trace?

_Your answer:_A log records single events, like "request received" or "tool failed". A trace follows one request through every step with inputs, outputs and timing. An n8n execution is a trace: trigger → If → AI Agent → shuttle_schedule tool → reply.


## Q3. Why should the log store a hashed chat ID rather than the raw one?

_Your answer:_A chat ID identifies a real person and can be used to message them, so a leaked log would expose users. A hash still lets us count unique users and follow one user's requests when debugging, without knowing who they are. I added a salt (shuttle-lab12-), so the hash can't be reversed by hashing guessed IDs. This follows Act 843's minimality and data security principles.


## Q4. Name three metrics you would watch for your team system after launch.

_Your answer:_Requests per day, error rate (failed executions and alerts), and p95 latency. For KUAPA I'd also watch how often it refers farmers to an extension officer: a jump there would mean it's failing on real questions.

