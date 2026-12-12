"""Walk Scenario 1 (normal booking) from spec.md by calling the stubs in order."""
import tools_stub as t

step = 0


def show(kind, text):
    global step
    step += 1
    print(f"{step:>2}. {kind:<8} {text}")


message = "I'd like to see a doctor on Thursday morning."
phone = "024 000 0000"
chat = "chat-7731"

print("Scenario 1: Normal booking\n")
show("Percept", f'Booking request received: "{message}"')
flags = t.check_red_flags(message)
show("Other", f"Red-flag check: {flags or 'none found'}")
if flags:
    raise SystemExit("Red flag found: this message belongs to Scenario 2.")
show("Goal", "Patient is identified (G11)")
show("Action", f"find_patient({phone!r})")
patient = t.find_patient(phone)
show("Percept", f"Patient record: {patient['patient_id']}, {patient['name']}")
show("Goal", "Suitable slot is found (G12)")
show("Action", "check_availability('2026-12-17', 'morning')")
slots = t.check_availability("2026-12-17", "morning")
show("Percept", "Free slots: " + ", ".join(f"{s['time']} ({s['doctor']})" for s in slots))
offer = "Free slots on Thursday: " + ", ".join(s["time"] for s in slots) + ". Which suits you?"
show("Action", f"send_message: {t.send_message(chat, offer)['text']}")
choice = slots[0]
show("Percept", f"Patient chooses {choice['time']}")
show("Action", f"book_slot({patient['patient_id']!r}, {choice['slot_id']!r})")
booking = t.book_slot(patient["patient_id"], choice["slot_id"])
show("Percept", f"Booking reference: {booking['booking_ref']}")
show("Goal", "Patient knows the booking details (G13)")
confirm = (f"Booked: Thursday {choice['date']} at {choice['time']} with {choice['doctor']}. "
           f"Reference {booking['booking_ref']}.")
show("Action", f"send_message: {t.send_message(chat, confirm)['text']}")
print("\nScenario 1 completed in", step, "steps.")

print("\nRed-flag check on the Scenario 2 trigger:")
print(t.check_red_flags("Can I book for tomorrow? I've had chest pain since this morning."))