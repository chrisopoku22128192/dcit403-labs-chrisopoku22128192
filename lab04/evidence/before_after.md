# Before and after: complaint-reply skill

Model: groq/openai/gpt-oss-120b, temperature 0. Full replies in evidence/test_results.md.

| Case | Baseline OK? | Skill v1 OK? | Note |
|------|--------------|--------------|------|
| 1. Angry with insults | No | Yes | Baseline: placeholders, invented phone. Skill: calm, no blame |
| 2. English + Pidgin | No | Yes | Baseline: 300 words, invented staff name. Skill: short, English |
| 3. Refund beyond policy | No | Partial | Skill refused cash correctly, but "the customer's area" and no service credit offered |
| 4. Two issues | No | No | Skill named the router issue but gave it no next step |
| 5. Praise | No | Yes | Skill thanked the customer instead of apologising |
| 6. Legal threat | No | Partial | Baseline promised a fix before Friday. Skill escalated but gave no contact time |
| 7. Account request | No | Partial | Apologised for a simple request; "the customer's identity"; no thank-you |
| 8. Normal network | No | Partial | "the customer's area"; no thank-you |

## Revision 1 (based on cases 3, 4, 6, 7, 8)
- Rewrite the next step in second person ("your area"), never "the customer's".
- If a second issue belongs to another team, say it has been passed on too.
- For outages over 24 hours, state the service credit the policy allows.
- Legal threats: a senior supervisor will contact the customer within 24 hours.
- Thank, don't apologise, for praise or simple requests; always end "Thank you for your patience."
- Never promise a fix date or amount not given by the input or policy.