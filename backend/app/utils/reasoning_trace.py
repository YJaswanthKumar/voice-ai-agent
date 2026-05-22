def generate_reasoning_trace(
    memory
):

    return {

        "intent": memory.get("intent"),

        "doctor": memory.get("doctor"),

        "slot": memory.get("slot"),

        "language": memory.get("language"),

        "state": memory.get("state")
    }