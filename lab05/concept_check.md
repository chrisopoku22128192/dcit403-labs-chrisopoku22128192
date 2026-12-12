# Lab 5 Concept Check

**1. Three sources of beliefs**
Training data (fixed in the weights), the current conversation
(short-term memory) and retrieved or stored data (long-term memory).
Training data can be wrong without anyone noticing: it may be out of
date, and the model states it as confidently as a retrieved fact.

**2. Why overlap**
So a fact that falls on a chunk boundary is not cut in half. In my
step 3 output, the top chunk starts mid-sentence ("between 7:00am and
10:00am"): those 100 characters repeat from the previous chunk, so
the fasting window survives whole in at least one chunk.

**3. Lab opens at 7am on Saturday (no document says so)**
A hallucination: an ungrounded answer. Two ways to reduce it:
- Strict answer rules: answer only from the context, cite the source
  file, and give an exact refusal sentence otherwise (my Q9 and Q10).
- Better retrieval: when the right chunk is missing, the model is
  tempted to guess. Raising k from 3 to 5 fixed my Q4.

**4. Why rewrite "What about Sunday?"**
On its own it has no subject, so its embedding matches nothing
specific. My agent rewrote it as "What time does the lab open on
Sunday?" before retrieving, and found the right chunk
(evidence/step4_demo.txt).
