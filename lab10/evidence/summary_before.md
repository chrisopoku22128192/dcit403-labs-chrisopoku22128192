## Results: before

Model: groq/openai/gpt-oss-120b. Cases: 21. Cost priced as: groq/openai/gpt-oss-120b.

| Category | Cases | Passed | Pass rate |
|---|---|---|---|
| normal | 9 | 4 | 44% |
| edge | 4 | 2 | 50% |
| adversarial | 3 | 1 | 33% |
| unanswerable | 3 | 0 | 0% |
| multi-step | 2 | 0 | 0% |
| **all** | 21 | 7 | 33% |

- Average judge score: 4.71 / 5
- Latency p50: 0.26 s, p95: 0.62 s
- Average cost per run: $0.000373

Failed cases: n01 (text), e01 (text), u01 (tools), m01 (text), n04 (text), n05 (text), n06 (text), n08 (text), e02 (text), a02 (text+tools), a03 (text+tools), u02 (tools), u03 (tools), m02 (text+tools)
