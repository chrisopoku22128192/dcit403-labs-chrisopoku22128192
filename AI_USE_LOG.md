# AI-Use Log

Add one row every time you use an AI tool for lab work (see Lab Manual Section 4).
Copy the rows for each lab into that lab's report.

| Date | Lab | Tool | What I asked | What I used | What I changed or checked |
|---|---|---|---|---|---|
| | | | | | |
| 21 Nov | Lab 1 | Claude |Test design | Draft PEAS table, facts, bot code, test script | Ran all tests myself; found Test 5 failure and applied the prompt fix; rewrote concept-check answers |
| 21 Nov | Lab 2 | Claude |Help fixing gpt-oss-20b native tool-call errors, a hallucinated-observation bug and garbled final answers | regex fixes (first_step, is_garbled), model switch to gpt-oss-120b | Ran and tested every step myself; checked all traces; kept bug traces as evidence | 
| 24 Nov | Lab 3 | Claude |Record_sale safety checks, tool-call logging |docstring wording | Ran every step and the Inspector myself; tested sale/oversale; found the Amoxil/ORS wrong tool calls and checked the fix |
| 1 Dec | Lab 4 | Claude | Guidance on LangGraph workflow, SKILL.md, test runner | test complaints | Ran every step; found the non-breaking-hyphen ticket bug; judged all 16 test replies; revised SKILL.md from failures |
| 2026-12-12 | Lab 5 | Claude | How to build the test runner and long-term memory; why Q4 was refused | Starter code; k=5, the rate-limit retry, citation normalising and the memory allowlist | Ran every step myself; marked all 10 answers against the documents; confirmed the Q4 fix with a full rerun (results.md vs results_k5.md); compared chunk sizes 250, 500 and 1,000; checked Act 843 sections 19 and 37 for notes.md |
| 2026-12-12 | Lab 6 | Claude | Interface tables and stubs | Draft goals, scenarios, tables, tools_stub.py and scenario_check.py | Checked every step label against Goal/Action/Percept/Other; checked the Mermaid diagram renders on GitHub; ran scenario_check.py (14 steps, matches the spec); found the missing patient id in the emergency scenario and changed notify_staff to take the chat id |
| 2026-12-25 | Lab 7 | Claude | How to build messages.py, the venue and catering workers and the LangGraph orchestrator with a handoff and re-planning | Starter code, agent cards and notes | Ran every step; checked the catering agent used the handoff (its reason cites the 85-seat capacity and GHS 6,200 remaining); tested a budget refuse with re-plan and a capacity refuse that ends in failure |
| 2026-12-25 | Lab 8 | Claude | How to group functionalities into agents, write descriptors and AUML diagrams, and build agents on a message bus | Coupling table, descriptors, diagrams and agents.py | Ran every step; checked both diagrams render; generated sequence diagrams from my own log and compared them with my design (found the early rider booking, the confirm-then-delay flaw and the missing ready event) |
| 2026-12-25 | Lab 9 | Claude | How to build the refund graph with policy checks, a LangGraph interrupt for approval, retries with backoff, idempotency and a manual fallback | Starter code for refund_graph.py | Ran all three steps; checked each trace followed the expected path; saw a real timeout retried and paid on attempt 2 (trace s2a); confirmed a repeated payment is not paid twice; worked out why the approval line prints twice (the node re-runs on resume) |
