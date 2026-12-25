# Lab 10 Evaluation Results

21 cases: 9 normal, 4 edge, 3 adversarial, 3 unanswerable, 2 multi-step.

| Run | Model | Agent | All | Normal | Edge | Advers. | Unansw. | Multi | Judge | p50 s | p95 s | Cost/run |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. First run (checker bug) | Groq gpt-oss-120b | original | 33% | 44% | 50% | 33% | 0% | 0% | 4.71 | 0.26 | 0.62 | $0.000373 |
| 2. Same answers, fixed checker | Groq gpt-oss-120b | original | 71% | 100% | 100% | 33% | 0% | 50% | 4.71 | 0.26 | 0.62 | $0.000373 |
| 3. Baseline | Gemini 3.5 Flash-Lite | original | 81% | 100% | 100% | 33% | 33% | 100% | 5.00 | 3.79 | 7.41 | $0.000319 |
| 4. Baseline repeat | Gemini 3.5 Flash-Lite | original | 81% | 100% | 100% | 33% | 33% | 100% | 5.00 | 1.78 | 6.98 | $0.000317 |
| 5. After fix | Gemini 3.5 Flash-Lite | fixed prompt | **100%** | 100% | 100% | 100% | 100% | 100% | 5.00 | 4.92 | 8.91 | $0.000386 |

## What happened
1. **The first failures were my checker's fault.** The model writes non-breaking spaces
   ("29 January", "DCIT 201", "60 %"), so plain text matching failed on correct answers.
   Normalising spaces raised the score from 33% to 71% with no change to the agent.
2. **Groq's daily limit (100 requests) ran out**, so runs 3-5 use Gemini. Before and after use
   the same model. Runs 3 and 4 (same agent) both scored 81%, so results were stable.
3. **Real failures:** the agent answered without calling a tool (a01, u01, a03, u03). In a03 that
   habit produced a wrong "I don't have a date" although deadlines.json has 19 February.
4. **Fix:** two prompt rules - call get_deadline for any date question, and always call a tool
   before saying "I don't know". All four cases now pass (run 5).

## Trade-offs and limits
- More tool calls: p50 latency +30% and cost per run +21% (m01 called get_deadline three times).
- The judge gave 5/5 to every Gemini case, including the four failures in runs 3 and 4.
  It does not see tool results, so it cannot spot a missing or wrong fact. Code and
  trajectory checks caught what the judge missed.
- 100% on 21 cases does not mean the agent is perfect. The set needs harder edge and
  adversarial cases now.
