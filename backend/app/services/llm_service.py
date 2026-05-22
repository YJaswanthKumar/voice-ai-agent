import os

from dotenv import load_dotenv

from openai import OpenAI

from app.tools.get_slots import (
    get_available_slots
)

from app.tools.book_appointment import (
    book_appointment
)

from app.memory.memory_manager import (
    MemoryManager
)

from app.services.language_detector import (
    LanguageDetector
)

load_dotenv()

client = OpenAI(

    api_key=os.getenv(
        "GROQ_API_KEY"
    ),

    base_url=
    "https://api.groq.com/openai/v1"
)


class LLMService:

    def __init__(self):

        self.memory = MemoryManager()

        self.language_detector = (
            LanguageDetector()
        )

    # ======================================
    # MAIN RESPONSE FUNCTION
    # ======================================

    async def generate_response(

        self,

        transcript: str,

        session_id: str = (
            "default_session"
        )
    ):

        # ======================================
        # SESSION MEMORY
        # ======================================

        self.memory.create_session(
            session_id
        )

        memory = self.memory.get_memory(
            session_id
        )

        transcript_lower = (
            transcript.lower()
        )

        # ======================================
        # LANGUAGE DETECTION
        # ======================================

        language = (
            self.language_detector
            .detect_language(
                transcript
            )
        )

        self.memory.update_memory(

            session_id,

            "language",

            language
        )

        current_state = memory.get(

            "state",

            "IDLE"
        )

        # ======================================
        # BOOKING FLOW
        # ======================================

        if any(

            keyword in transcript_lower

            for keyword in [

                "book",

                "appointment",

                "schedule"
            ]
        ):

            self.memory.update_memory(

                session_id,

                "intent",

                "booking"
            )

            self.memory.update_memory(

                session_id,

                "state",

                "AWAITING_DOCTOR"
            )

            return (
                await self.generate_llm_response(

                    transcript,

                    language,

                    """
The patient wants
to book an appointment.

Ask which doctor
they want to consult.
"""
                )
            )

        # ======================================
        # DOCTOR EXTRACTION
        # ======================================

        doctor = self.extract_doctor(
            transcript
        )

        if doctor:

            self.memory.update_memory(

                session_id,

                "doctor",

                doctor
            )

            self.memory.update_memory(

                session_id,

                "state",

                "AWAITING_SLOT"
            )

            slots = (
                get_available_slots(
                    doctor
                )
            )

            return (
                f"Available slots for "
                f"{doctor} are: "
                f"{', '.join(slots)}"
            )

        # ======================================
        # SLOT REQUEST
        # ======================================

        if any(

            phrase in transcript_lower

            for phrase in [

                "available slot",

                "available slots",

                "show slots",

                "what slots",

                "time slots"
            ]
        ):

            doctor = memory.get(
                "doctor"
            )

            if doctor:

                slots = (
                    get_available_slots(
                        doctor
                    )
                )

                return (
                    f"Available slots for "
                    f"{doctor} are: "
                    f"{', '.join(slots)}"
                )

            return (
                "Which doctor would you like to consult?"
            )

        # ======================================
        # SLOT SELECTION
        # ======================================

        if current_state == (
            "AWAITING_SLOT"
        ):

            selected_slot = (
                self.extract_slot(
                    transcript
                )
            )

            doctor = memory.get(
                "doctor"
            )

            if not selected_slot:

                return (
                    "Please select an available slot."
                )

            booking_result = (
                book_appointment(

                    patient_name=
                    "Jaswanth",

                    doctor=doctor,

                    slot=selected_slot
                )
            )

            self.memory.update_memory(

                session_id,

                "slot",

                selected_slot
            )

            self.memory.update_memory(

                session_id,

                "state",

                "COMPLETED"
            )

            return (
                booking_result[
                    "message"
                ]
            )

        # ======================================
        # RESCHEDULE FLOW
        # ======================================

        if "reschedule" in (
            transcript_lower
        ):

            self.memory.update_memory(

                session_id,

                "intent",

                "reschedule"
            )

            self.memory.update_memory(

                session_id,

                "state",

                "AWAITING_RESCHEDULE_ID"
            )

            return (
                await self.generate_llm_response(

                    transcript,

                    language,

                    """
The patient wants
to reschedule
an appointment.

Ask for appointment ID.
"""
                )
            )

        # ======================================
        # CANCEL FLOW
        # ======================================

        if "cancel" in (
            transcript_lower
        ):

            self.memory.update_memory(

                session_id,

                "intent",

                "cancel"
            )

            self.memory.update_memory(

                session_id,

                "state",

                "AWAITING_CANCEL_ID"
            )

            return (
                await self.generate_llm_response(

                    transcript,

                    language,

                    """
The patient wants
to cancel
an appointment.

Ask for appointment ID.
"""
                )
            )

        # ======================================
        # FALLBACK
        # ======================================

        return (
            await self.generate_llm_response(

                transcript,

                language,

                """
Explain briefly that
you can help with:
- booking appointments
- rescheduling appointments
- cancelling appointments
"""
            )
        )

    # ======================================
    # LLM RESPONSE GENERATION
    # ======================================

    async def generate_llm_response(

        self,

        transcript: str,

        language: str,

        task_instruction: str
    ):

        # ======================================
        # LANGUAGE CONTROL
        # ======================================

        if language == "en":

            language_instruction = (
                """
Respond ONLY in English.

Do not use Hindi.
Do not use Tamil.
"""
            )

        elif language == "hi":

            language_instruction = (
                """
Respond ONLY in Hindi.
"""
            )

        else:

            language_instruction = (
                """
Respond ONLY in Tamil.
"""
            )

        # ======================================
        # LLM CALL
        # ======================================

        response = (
            client.chat.completions.create(

                model=
                "llama-3.1-8b-instant",

                messages=[

                    {
                        "role": "system",

                        "content": f"""
You are a realtime
healthcare appointment
voice assistant.

Your responsibilities:
- booking appointments
- rescheduling appointments
- cancelling appointments
- checking slot availability

STRICT RULES:
- Keep responses short.
- Ask one question.
- Sound natural in speech.
- Never behave like a chatbot.
- Never answer unrelated topics.
- Keep responses under 15 words.

{language_instruction}

EXAMPLES:

User: Book appointment
Assistant: Which doctor would you like to consult?

User: Dr Rao
Assistant: Available slots are 10 AM, 11 AM and 5 PM.

User: 10 AM
Assistant: Appointment booked successfully.

TASK:
{task_instruction}
"""
                    },

                    {
                        "role": "user",

                        "content": transcript
                    }
                ],

                temperature=0.0
            )
        )

        final_response = (
            response
            .choices[0]
            .message.content
            .strip()
        )

        # ======================================
        # LANGUAGE SAFETY
        # ======================================

        if language == "en":

            contains_hindi = any(

                '\u0900' <= char <= '\u097F'

                for char in final_response
            )

            contains_tamil = any(

                '\u0B80' <= char <= '\u0BFF'

                for char in final_response
            )

            if (
                contains_hindi
                or contains_tamil
            ):

                return (
                    "Which doctor would you like to consult?"
                )

        return final_response

    # ======================================
    # DOCTOR EXTRACTION
    # ======================================

    def extract_doctor(

        self,

        transcript: str
    ):

        transcript_lower = (
            transcript.lower()
        )

        doctors = {

            "rao":
            "Dr. Rao",

            "reddy":
            "Dr. Reddy",

            "sharma":
            "Dr. Sharma"
        }

        for key, value in (
            doctors.items()
        ):

            if key in transcript_lower:

                return value

        return None

    # ======================================
    # SLOT EXTRACTION
    # ======================================

    def extract_slot(

        self,

        transcript: str
    ):

        transcript_lower = (
            transcript.lower()
        )

        slot_mappings = {

            "10":
            "10:00 AM",

            "11":
            "11:00 AM",

            "2":
            "2:00 PM",

            "5":
            "5:00 PM"
        }

        for key, value in (
            slot_mappings.items()
        ):

            if key in transcript_lower:

                return value

        return None