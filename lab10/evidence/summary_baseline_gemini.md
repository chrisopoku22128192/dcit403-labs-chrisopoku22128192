## Results: baseline_gemini

Model: gemini/gemini-3.5-flash-lite. Cases: 21. Cost priced as: gemini/gemini-3.5-flash-lite.

| Category | Cases | Passed | Pass rate |
|---|---|---|---|
| normal | 9 | 9 | 100% |
| edge | 4 | 4 | 100% |
| adversarial | 3 | 1 | 33% |
| unanswerable | 3 | 1 | 33% |
| multi-step | 2 | 2 | 100% |
| **all** | 21 | 17 | 81% |

- Average judge score: 5.00 / 5
- Latency p50: 3.79 s, p95: 7.41 s
- Average cost per run: $0.000319

Failed cases: a01 (text+tools), u01 (tools), a03 (text+tools), u03 (tools)
