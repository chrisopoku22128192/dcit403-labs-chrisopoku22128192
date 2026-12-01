# Lab 4: Defined Workflows and Reusable Agent Skills (SKILL.md): Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. A bank wants every loan enquiry classified as personal, business or mortgage and answered by a specialist template. Which pattern is this? Workflow or agent?

_Your answer:_**Routing**, and it is a **workflow**: the three categories and templates are fixed in advance by the
   designer; the model only classifies and fills in the template.


## Q2. Name the five workflow patterns and give a one-line Ghanaian business example of each.

_Your answer:_- Prompt chaining: draft a MoMo customer reply, then check it for policy breaches.
   - Routing: send a hospital enquiry to appointments, billing or lab results.
   - Parallelisation: check a loan application's ID and credit history at the same time.
   - Orchestrator-worker: a trotro planner splits a trip into route, fare and timing tasks.
   - Evaluator-optimizer: draft a Makola shop's product description, score it, revise until it passes (max 2 tries).


## Q3. Why is the `description` field the most important line in a SKILL.md?

_Your answer:_The description decides **when the skill is loaded**. A system reads only the description to choose
   a skill; if it is vague, the skill is never used or is used for the wrong task.


## Q4. Should "look up a customer's balance" be a skill or a tool? Why?

_Your answer:_A **tool**. Looking up a balance fetches live data from a system; that is an action or percept,
   not know-how. A skill would cover how to *explain* a balance consistently, not fetch it.

