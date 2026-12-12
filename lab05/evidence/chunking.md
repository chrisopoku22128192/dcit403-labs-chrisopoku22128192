# Chunk Size Tuning

Same 10 questions, k = 5, overlap = 20% of chunk size. Only the chunk size changed.

| Chunk size | Chunks stored | Correct | Grounded | Rate-limit hits | Text sent per question (approx.) |
|---|---|---|---|---|---|
| 250 | 26 | 10/10 | 10/10 | 0 | 1,250 characters |
| 500 | 14 | 10/10 | 10/10 | 0 | 2,500 characters |
| 1,000 | 8 | 10/10 | 10/10 | 5 | 5,000 characters |

Baseline before tuning: size 500 with k = 3 scored 9/10. Q4 (ultrasound) was a false refusal because the "Services we do not provide" chunk ranked below 3rd.

## What changed
- **Accuracy did not change.** The five documents are short, so every size held the facts needed.
- **Cost did.** At 1,000, k = 5 returned 5 of 8 chunks: about 60% of all clinic text in every prompt. That hit Groq's rate limit five times. At 250 and 500 it never did.
- **Precision rose as chunks shrank.** At 250, retrieved chunks came from fewer files (often 2 instead of 4–5), so the context was more focused.
- **Smaller chunks split facts.** At 250, Q7 cited only opening_hours.md: the fasting window and the Saturday hours happened to be in the same small chunk, and lab_test_preparation.md was not needed.

## Conclusion
k mattered more than chunk size here: k = 3 to k = 5 fixed Q4, while chunk size changed nothing in accuracy. I kept size 500 with k = 5. It costs half as much as 1,000 and keeps each section of a document mostly in one chunk. With a larger document set, 1,000 would also lose precision, not just money.
