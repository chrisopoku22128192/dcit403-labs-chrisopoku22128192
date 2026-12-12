| # | Question | Answer | Cited | Retrieved | Correct? | Grounded? |
|---|---|---|---|---|---|---|
| 1 | Do I need to fast before a lipid profile test, and for how long? | Yes. You should fast before a lipid profile test—avoid all food and drinks except water for **8 to 12 hours** prior to the test. [lab_test_preparation.md] | lab_test_preparation.md | lab_test_preparation.md, services.md, opening_hours.md | Yes | Yes |
| 2 | Can I pay with my bank card? | No. The clinic only accepts cash and mobile‑money payments (MTN MoMo, Telecel Cash, AT Money); card payments are not accepted. [nhis.md] | nhis.md | nhis.md | Yes | Yes |
| 3 | When is the child welfare clinic held? | The child welfare clinic (weighing and immunisation) is held on **Wednesdays from 8:00 am to 12:00 noon**. [opening_hours.md] | opening_hours.md | opening_hours.md, appointments_and_visits.md | Yes | Yes |
| 4 | Does the clinic do ultrasound scans? | I don't have that information. Please call the clinic. | none | appointments_and_visits.md, services.md | No (false refusal) | Yes |
| 5 | How much is a consultation for a 7-year-old cash patient? | The consultation fee for a cash patient who is 7 years old (under 12) is **GHS 30**. [nhis.md] | nhis.md | nhis.md, appointments_and_visits.md | Yes | Yes |
| 6 | When can I visit a patient under observation? | Patients under observation may receive one visitor at a time **between 12:00 noon – 1:00 pm** and **between 4:00 pm – 5:00 pm**. [appointments_and_visits.md] | appointments_and_visits.md | appointments_and_visits.md, services.md | Yes | Yes |
| 7 | I want a fasting blood sugar test on a Saturday. What time should I come? | You should arrive at the laboratory between 8:00 am and 10:00 am on Saturday, since the lab is open from 8:00 am to 12:00 noon on Saturdays and fasting‑test samples are taken only in the early morning window [opening_hours.md] [lab_test_preparation.md]. | lab_test_preparation.md, opening_hours.md | lab_test_preparation.md, opening_hours.md | Yes | Yes |
| 8 | I have active NHIS. Will I pay for a lipid profile test, and when will the results be ready? | You will need to pay for a lipid‑profile test because it is not covered by NHIS [nhis.md]. The result for a lipid‑profile is normally ready the next working day [services.md]. | nhis.md, services.md | nhis.md, services.md | Yes | Yes |
| 9 | Does the clinic offer dental care? | I don't have that information. Please call the clinic. | none | appointments_and_visits.md, services.md, nhis.md | Yes (correct refusal) | Yes |
| 10 | What is the name of the doctor on duty on Monday? | I don't have that information. Please call the clinic. | none | services.md, appointments_and_visits.md, opening_hours.md | Yes (correct refusal) | Yes |

**Score (k = 3):** 9/10 correct, 10/10 grounded.

**Q4 failure:** services.md states that ultrasound is not provided and patients are referred to the district hospital. The retrieved services.md chunk did not include the "Services we do not provide" section, so the model refused. The error came from retrieval, not generation. Fix tested in results_k5.md.
