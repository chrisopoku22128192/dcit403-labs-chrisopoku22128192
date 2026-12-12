# Long-term Memory: What the Assistant Must Never Store

memory.json keeps one field per user: preferred language.
The allowlist in rag_agent.py (ALLOWED_FIELDS) enforces this in code,
so any other field is refused (see evidence/memory_demo.txt).

1. **No diagnoses, symptoms or test results.** Health data is special
   personal data, and processing it is prohibited without consent under
   Section 37 of the Data Protection Act, 2012 (Act 843). A help desk
   that answers opening-hours questions has no need for it.
2. **No NHIS numbers, Ghana Card numbers or phone numbers.** Section 19
   (minimality) allows processing only where it is necessary, relevant
   and not excessive. Answering from public clinic documents needs none
   of these, and a leaked ID number enables fraud.
3. **No full conversation logs in long-term memory.** Patients mention
   symptoms in passing. Keeping history only for the session means
   sensitive details are not retained longer than needed.
