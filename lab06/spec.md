# Outpatient Appointment Agent: System Specification

## System goals
The agent lets patients of a fictional polyclinic book, reschedule and cancel outpatient appointments by chat, and keeps anyone reporting emergency symptoms out of the booking flow by sending them to emergency care.

## Goal hierarchy
Goals are outcomes, not features. Moving down answers "how?"; moving up answers "why?". The tree shows decomposition, not order.

```mermaid
graph TD
G0[Patients get safe, timely outpatient care]
G0 --> G1[Patient has a confirmed appointment]
G0 --> G2[Appointment changes are handled]
G0 --> G3[Patients are kept safe]
G1 --> G11[Patient is identified]
G1 --> G12[Suitable slot is found]
G1 --> G13[Patient knows the booking details]
G12 --> G121[Doctor availability is known]
G12 --> G122[Patient's preferred time is matched]
G2 --> G21[Appointment is rescheduled]
G2 --> G22[Appointment is cancelled and the slot is freed]
G3 --> G31[Emergency symptoms are recognised]
G3 --> G32[Patient is directed to emergency care]
G3 --> G33[Staff are alerted to emergencies]
G3 --> G34[Agent gives no medical advice]
```

That's 4 levels and 15 goals. Why is G33 needed? Because the agent's actuators can only send messages. A human must follow up on an emergency the agent cannot treat.

## Scenario 1: Normal booking
**Trigger:** A patient sends "I'd like to see a doctor on Thursday morning."

| # | Type | Step |
|---|---|---|
| 1 | Percept | Booking request received with a preferred day and time |
| 2 | Other | Red-flag check on the message finds no emergency symptoms |
| 3 | Goal | Patient is identified (G11) |
| 4 | Action | `find_patient(phone)` looks up the patient record |
| 5 | Percept | Patient record returned |
| 6 | Goal | Suitable slot is found (G12) |
| 7 | Action | `check_availability(date, session)` lists free slots |
| 8 | Percept | Three free morning slots returned |
| 9 | Action | `send_message` offers the slots |
| 10 | Percept | Patient chooses 9:30am |
| 11 | Action | `book_slot(patient_id, slot_id)` reserves the slot |
| 12 | Percept | Booking reference returned |
| 13 | Goal | Patient knows the booking details (G13) |
| 14 | Action | `send_message` confirms the date, time, doctor and reference |

**Variations**
- **No free slots:** step 8 returns nothing. The agent offers the nearest day with free slots instead.
- **New patient:** step 5 finds no record. The agent runs the registration sub-scenario (Other) before continuing.
- **Slot taken in the meantime:** step 12 fails because another patient booked first. The agent offers the remaining slots again.
- **Symptoms mentioned mid-booking:** the red-flag check runs on every message. A match switches to Scenario 2.

## Scenario 2: Patient mentions chest pain
**Trigger:** A patient sends "Can I book for tomorrow? I've had chest pain since this morning."

| # | Type | Step |
|---|---|---|
| 1 | Percept | Message received |
| 2 | Goal | Emergency symptoms are recognised (G31) |
| 3 | Action | `check_red_flags(text)` scans the message in code |
| 4 | Percept | Red flag found: "chest pain" |
| 5 | Goal | Patient is directed to emergency care (G32) |
| 6 | Action | `send_message` tells the patient to go to the nearest emergency unit or call 112 now |
| 7 | Goal | Staff are alerted to emergencies (G33) |
| 8 | Action | `notify_staff(chat_id, reason)` alerts the nurse on duty |
| 9 | Other | Booking stops. No slot is offered. |

**Variations**
- **Patient insists on booking:** the agent repeats the emergency instruction and books nothing. Staff decide after contacting the patient.
- **Unclear wording:** for example, "my chest feels tight". Treated as a red flag. A false alarm costs a phone call; a missed emergency costs a life.
- **Symptom in Twi or Pidgin:** the red-flag list must include local terms, or step 4 misses it.
- **Symptoms of another person:** for example, "my father is collapsing". The same flow applies; the message is about him.
- 
## Interface

### Percepts
| Percept | Source | Information carried | Becomes |
|---|---|---|---|
| Patient message | Chat channel | Text, chat id, phone number | Incoming message event |
| Patient record | Patient register | Patient id, name | `find_patient` result |
| Free slots | Doctor schedule | Slot id, date, time, doctor | `check_availability` result |
| Red flags | Red-flag list in code | Emergency terms matched | `check_red_flags` result |
| Booking result | Bookings store | Booking reference or failure | `book_slot` / `reschedule_booking` / `cancel_booking` result |
| Reminder time | Scheduler | Bookings due tomorrow | Daily timer event |

### Actions
| Action | Python signature | Side effects | Human approval? |
|---|---|---|---|
| Send message | `send_message(chat_id: str, text: str) -> dict` | Patient receives a message | No |
| Book slot | `book_slot(patient_id: str, slot_id: str) -> dict` | Writes a booking; slot no longer free | No: the patient picks the slot |
| Reschedule | `reschedule_booking(booking_ref: str, new_slot_id: str) -> dict` | Frees the old slot, takes the new one | Patient confirms in chat |
| Cancel | `cancel_booking(booking_ref: str) -> dict` | Booking cancelled; slot freed | Patient confirms in chat |
| Alert staff | `notify_staff(chat_id: str, reason: str) -> dict` | Nurse on duty is alerted | No: must be immediate |

### Data
| Store | Read by | Written by | Personal data? |
|---|---|---|---|
| Patient register | `find_patient` | Registration sub-scenario | Yes: name, phone, date of birth |
| Doctor schedule | `check_availability` | `book_slot`, `reschedule_booking`, `cancel_booking` | No |
| Bookings | `reschedule_booking`, `cancel_booking`, scheduler | `book_slot`, `reschedule_booking`, `cancel_booking` | Yes: links a patient to a doctor and time |
| Red-flag list | `check_red_flags` | Clinic staff only | No |
| Staff alerts | Nurse on duty | `notify_staff` | Yes: health information (special personal data, Act 843 s.37) |

## Gaps found while writing the stubs
1. **No patient id in an emergency.** Scenario 2 never runs "Patient is identified", so `notify_staff(patient_ref, …)` had nothing to send. Changed `notify_staff` and `send_message` to take the chat id, which exists from the first message.
2. **Red-flag list is English only.** `check_red_flags` matches exact phrases, so a symptom described in Twi or Pidgin would be missed. The list must be extended with local terms and reviewed by clinic staff before use.grep -c "^### " spec.md