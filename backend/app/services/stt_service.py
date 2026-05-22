import os
import requests

from dotenv import load_dotenv

load_dotenv()


class DeepgramSTTService:

    def __init__(self):

        self.api_key = os.getenv(
            "DEEPGRAM_API_KEY"
        )

    # =====================================
    # TRANSCRIBE AUDIO
    # =====================================

    async def transcribe_audio(

        self,

        audio_data: bytes
    ):

        url = (
            "https://api.deepgram.com/v1/listen"
            "?model=nova-2"
            "&smart_format=true"
            "&punctuate=true"
            "&language=en"
        )

        headers = {

            "Authorization":
            f"Token {self.api_key}",

            "Content-Type":
            "audio/webm"
        }

        try:

            response = requests.post(

                url,

                headers=headers,

                data=audio_data
            )

            result = response.json()

            print(
                "Deepgram Result:",
                result
            )

            transcript = (

                result["results"]
                ["channels"][0]
                ["alternatives"][0]
                ["transcript"]
            )

            return transcript

        except Exception as error:

            print(
                f"STT Error: {error}"
            )

            return None