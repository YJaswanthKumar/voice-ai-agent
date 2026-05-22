from app.db.mock_db import available_slots


def get_available_slots(doctor: str):

    return available_slots.get(
        doctor,
        []
    )