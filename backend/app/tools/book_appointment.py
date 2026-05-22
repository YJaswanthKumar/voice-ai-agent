from app.db.mock_db import (
    appointments,
    available_slots
)


def book_appointment(
    patient_name: str,
    doctor: str,
    slot: str
):

    doctor_slots = available_slots.get(
        doctor,
        []
    )

    if slot not in doctor_slots:

        return {
            "success": False,
            "message": "Slot unavailable"
        }

    for appointment in appointments:

        if (
            appointment["doctor"] == doctor
            and appointment["slot"] == slot
        ):

            return {
                "success": False,
                "message": "Slot already booked"
            }

    new_appointment = {
        "patient_name": patient_name,
        "doctor": doctor,
        "slot": slot
    }

    appointments.append(new_appointment)

    return {
        "success": True,
        "message": (
            f"Appointment booked with "
            f"{doctor} at {slot}"
        )
    }