# Before and after: complaint-reply skill

Model: groq/openai/gpt-oss-120b, temperature 0. Full replies in evidence/test_results.md.

| Case | Baseline OK? | Skill v1 OK? | Skill v2 OK? | Note |
|------|--------------|--------------|--------------|------|
| 1. Angry with insults | No | Yes | - | Baseline: placeholders, invented phone. Skill: calm, no blame |
| 2. English + Pidgin | No | Yes | - | Baseline: 300 words, invented staff name. Skill: short, English |
| 3. Refund beyond policy | No | Partial | Yes | v2 offers the 2-day credit the policy allows; cash request sent to a supervisor |
| 4. Two issues | No | No | Partial | v2 passes the router issue to Network, but invents a 48-hour timeframe |
| 5. Praise | No | Yes | - | Skill thanked the customer instead of apologising |
| 6. Legal threat | No | Partial | Yes | v2: supervisor contact within 24 hours; baseline had promised a fix before Friday |
| 7. Account request | No | Partial | Yes | v2 thanks instead of apologising; "your identity" |
| 8. Normal network | No | Partial | Yes | v2: "your area", ends with thank-you |

Score: baseline 0/8, skill v1 3/8 (+4 partial), skill v2 7/8 (+1 partial).
"-" = already passed in v1, not re-run. Full v2 replies in evidence/test_results_v2.md.
## Revision 1 (based on cases 3, 4, 6, 7, 8)
- Rewrite the next step in second person ("your area"), never "the customer's".
- If a second issue belongs to another team, say it has been passed on too.
- For outages over 24 hours, state the service credit the policy allows.
- Legal threats: a senior supervisor will contact the customer within 24 hours.
- Thank, don't apologise, for praise or simple requests; always end "Thank you for your patience."
- Never promise a fix date or amount not given by the input or policy.