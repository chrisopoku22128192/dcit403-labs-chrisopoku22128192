"""Stubs for the outpatient appointment agent. One function per action or percept tool
in spec.md. All data is fake; nothing is stored or sent."""

RED_FLAGS = ["chest pain", "chest feels tight", "difficulty breathing", "can't breathe",
             "severe bleeding", "seizure", "collapsed", "collapsing", "unconscious"]


def find_patient(phone: str) -> dict | None:
    """Percept tool. Look up a patient by phone number. Returns the record or None if new."""
    return {"patient_id": "P-0142", "name": "Ama Mensah", "phone": phone}


def check_availability(date: str, session: str) -> list[dict]:
    """Percept tool. Free slots for a date and session ("morning" or "afternoon")."""
    return [{"slot_id": "S-0931", "date": date, "time": "09:30", "doctor": "Dr Owusu"},
            {"slot_id": "S-1015", "date": date, "time": "10:15", "doctor": "Dr Owusu"},
            {"slot_id": "S-1100", "date": date, "time": "11:00", "doctor": "Dr Boateng"}]


def check_red_flags(text: str) -> list[str]:
    """Percept tool, run in code on every message. Returns the emergency terms found."""
    lowered = text.lower()
    return [term for term in RED_FLAGS if term in lowered]


def book_slot(patient_id: str, slot_id: str) -> dict:
    """Action. Reserve a slot for a patient. Side effect: writes a booking and removes the slot."""
    return {"ok": True, "booking_ref": "BK-2026-0457", "patient_id": patient_id, "slot_id": slot_id}


def reschedule_booking(booking_ref: str, new_slot_id: str) -> dict:
    """Action. Move a booking to another slot. Side effect: frees the old slot, takes the new one."""
    return {"ok": True, "booking_ref": booking_ref, "slot_id": new_slot_id}


def cancel_booking(booking_ref: str) -> dict:
    """Action. Cancel a booking after the patient confirms. Side effect: frees the slot."""
    return {"ok": True, "booking_ref": booking_ref, "status": "cancelled"}


def send_message(chat_id: str, text: str) -> dict:
    """Action. Send a chat message. Side effect: the patient receives it.
    Uses the chat id, so it works before the patient is identified."""
    return {"ok": True, "to": chat_id, "text": text}


def notify_staff(chat_id: str, reason: str) -> dict:
    """Action. Alert the nurse on duty about an emergency. Side effect: a staff alert is raised.
    Takes the chat id, not a patient id: in an emergency the patient is never identified."""
    return {"ok": True, "alert_id": "AL-0088", "chat_id": chat_id, "reason": reason}