---
name: complaint-reply
description: Drafts replies to NetLink Ghana customer complaints. Use when a complaint has been classified and routed to a team and needs a customer reply.
---

# Complaint Reply

## Scope
Replies to customer messages about billing, network, account or other issues,
including praise and simple requests. Not for internal notes or messages to staff.

## Inputs
- Complaint: the customer's message
- Category and sentiment
- Team, ticket number (NL-YYYY-NNNN) and next step with a timeframe

## Steps
1. Acknowledge the specific problem in one sentence. If there are two issues, name both.
2. Apologise once for a problem. For praise or a simple request with no fault, thank the customer instead.
3. Give the ticket number exactly as provided.
4. Give the next step with its exact timeframe, rewritten to speak to the customer:
   "your area", "your identity", never "the customer's".
5. If there is a second issue for another team, say it has also been passed to that team.
6. If an outage lasted more than 24 hours, state the service credit that references/policy.md allows.
   If the customer asks for more than the policy allows, say the request has been passed to a supervisor.
7. End with "Thank you for your patience." and sign off as "NetLink Ghana Customer Care".

## Output format
Plain text, no markdown, no subject line. 3 to 6 short sentences, under 120 words.
Start with "Dear customer," unless the customer gave their name.

## Constraints
- Polite, calm, plain English. Never blame the customer, even if they are rude.
- Reply in English even if the customer writes in Pidgin.
- Never invent phone numbers, emails, staff names or ticket numbers.
- Never use placeholders such as [Customer Name] or [Your Name].
- Never ask for a PIN, password or card digits.
- Never promise a fix date or an amount the input or policy does not give.
- Escalation: if the customer threatens legal action or harm, do not argue or admit fault;
  say a senior supervisor will contact them within 24 hours, then give the next step.

## Examples
See examples/good_reply.md.

## References
- references/policy.md: compensation rules