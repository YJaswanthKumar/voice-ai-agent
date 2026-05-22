import json
import time

from fastapi import (
    APIRouter,
    WebSocket,
    WebSocketDisconnect
)

from app.services.stt_service import (
    DeepgramSTTService
)

from app.services.llm_service import (
    LLMService
)

router = APIRouter()

stt_service = (
    DeepgramSTTService()
)

llm_service = (
    LLMService()
)


@router.websocket("/audio")
async def audio_websocket(
    websocket: WebSocket
):

    await websocket.accept()

    print(
        "Audio client connected"
    )

    try:

        # =====================================
        # RECEIVE AUDIO BLOB
        # =====================================

        audio_data = (
            await websocket.receive_bytes()
        )

        print(
            "Audio blob received"
        )

        # =====================================
        # SPEECH TO TEXT
        # =====================================

        transcript = (
            await stt_service
            .transcribe_audio(
                audio_data
            )
        )

        if not transcript:

            await websocket.send_text(

                json.dumps({

                    "type":
                    "error",

                    "message":
                    "No transcript generated"
                })
            )

            return

        print(
            f"\nTranscript: "
            f"{transcript}"
        )

        # =====================================
        # LLM PROCESSING
        # =====================================

        start_time = (
            time.perf_counter()
        )

        response = (
            await llm_service
            .generate_response(
                transcript
            )
        )

        latency = (
            (
                time.perf_counter()
                - start_time
            ) * 1000
        )

        memory = (
            llm_service.memory
            .get_memory(
                "default_session"
            )
        )

        print(
            f"\nAI Response: "
            f"{response}"
        )

        print(
            f"\nLatency: "
            f"{latency:.2f} ms"
        )

        print(
            f"\nReasoning Trace: "
            f"{memory}"
        )

        # =====================================
        # SEND RESPONSE
        # =====================================

        await websocket.send_text(

            json.dumps({

                "type":
                "ai_response",

                "transcript":
                transcript,

                "response":
                response,

                "latency":
                latency,

                "reasoning_trace":
                memory
            })
        )

    except WebSocketDisconnect:

        print(
            "Audio client disconnected"
        )

    except Exception as error:

        print(
            f"WebSocket Error: "
            f"{error}"
        )

    finally:

        await websocket.close()

        print(
            "Connection closed"
        )