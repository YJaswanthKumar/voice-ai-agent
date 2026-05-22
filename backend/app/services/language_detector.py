class LanguageDetector:

    def detect_language(
        self,
        transcript: str
    ):

        tamil_keywords = [
            "வணக்கம்",
            "டாக்டர்",
            "நாளை"
        ]

        hindi_keywords = [
            "नमस्ते",
            "डॉक्टर",
            "कल"
        ]

        for word in tamil_keywords:

            if word in transcript:
                return "ta"

        for word in hindi_keywords:

            if word in transcript:
                return "hi"

        return "en"