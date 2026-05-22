from app.memory.session_memory import (
    session_memory
)


class MemoryManager:

    def create_session(
        self,
        session_id: str
    ):

        if session_id not in session_memory:

            session_memory[session_id] = {
                "intent": None,
                "doctor": None,
                "slot": None,
                "language": "en",
                "state": "IDLE"
            }

    def update_memory(
        self,
        session_id: str,
        key: str,
        value
    ):

        session_memory[session_id][key] = value

    def get_memory(
        self,
        session_id: str
    ):

        return session_memory.get(
            session_id,
            {}
        )