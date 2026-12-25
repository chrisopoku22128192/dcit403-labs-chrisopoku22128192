# Lab 9: Dynamic Workflows: Failure Handling and Human Approval: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Why is retrying a payment call dangerous unless the call is idempotent? What does idempotent mean?

_Your answer:_Idempotent means doing the same call twice has the same effect as doing it once. A payment call can time out after the money was sent, with only the reply lost. A blind retry would then pay twice. My pay() uses the order ID as an idempotency key: idempotency_check.txt shows the second call returns the first transaction ("already paid: no second payment"), with one ledger entry.


## Q2. Give one example each of a transient and a permanent failure in your team system.

_Your answer:_(KUAPA): Transient: the WhatsApp API or the model hits a rate limit or times out, so retry with backoff. Permanent: a farmer sends a photo of a crop KUAPA doesn't cover, or an unreadable image. Don't retry; explain and ask for a clearer photo, or refer them to an extension officer.


## Q3. Name four conditions that should trigger human approval.

_Your answer:_High-impact (money, health, legal), irreversible, unusual (outside normal limits, like refunds above GHS 300), and low-confidence.


## Q4. Map "approver rejects the refund" to a BDI term.

_Your answer:_Dropping an intention. The goal "refund this order" is no longer achievable, because the manager said no, so the agent ends the run and explains politely, as in trace 3. It's a normal outcome, not an error.

