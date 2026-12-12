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