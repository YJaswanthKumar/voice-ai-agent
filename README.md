# Voice AI Agent – Multilingual Clinical Appointment Assistant

## Overview

This project is a real-time multilingual Voice AI Agent for handling clinical appointment workflows.
The system supports:

* Appointment booking
* Slot availability checking
* Appointment rescheduling
* Appointment cancellation
* Real-time speech-to-text transcription
* AI-generated conversational responses
* Voice responses using browser speech synthesis
* Conversational memory and state tracking

The application uses:

* FastAPI WebSockets
* Deepgram Speech-to-Text
* Groq LLM
* Next.js frontend
* Conversational orchestration with memory

---

# Features

## Speech-to-Text (STT)

Uses Deepgram for audio transcription.

Features:

* Browser microphone recording
* Audio blob upload
* Accurate speech recognition
* Real-time transcript processing

---

## LLM-Based Conversational AI

Uses Groq with:

* Llama 3.1 8B Instant model
* Deterministic orchestration
* Natural conversational responses
* Short voice-optimized replies

---

## Multilingual Support

Supports:

* English
* Hindi
* Tamil

Language detection is handled automatically.

---

## Appointment Workflow Support

### Booking Flow

Example:

```text
User: Book an appointment
AI: Which doctor would you like to consult?
```

### Doctor Selection

```text
User: Doctor Rao
AI: Available slots for Dr. Rao are: 10:00 AM, 11:00 AM...
```

### Slot Booking

```text
User: Book for 5PM
AI: Appointment booked with Dr. Rao at 5:00 PM
```

### Reschedule Flow

```text
User: Reschedule my appointment
AI: Please provide your appointment ID.
```

### Cancellation Flow

```text
User: Cancel my appointment
AI: Please provide your appointment ID.
```

---

# Tech Stack

## Backend

* Python
* FastAPI
* WebSockets
* Deepgram API
* Groq API

## Frontend

* Next.js
* React
* TypeScript
* Tailwind CSS

---

# Project Architecture

```text
Frontend (Next.js)
    ↓
Audio Recording
    ↓
WebSocket Transfer
    ↓
FastAPI Backend
    ↓
Deepgram STT
    ↓
Transcript
    ↓
Groq LLM
    ↓
Memory + State Machine
    ↓
AI Response
    ↓
Frontend UI + Voice Output
```

---

# Conversational State Machine

The backend maintains conversational state using memory.

States:

* IDLE
* AWAITING_DOCTOR
* AWAITING_SLOT
* COMPLETED
* AWAITING_RESCHEDULE_ID
* AWAITING_CANCEL_ID

---

# Reasoning Trace

Each request logs:

* intent
* doctor
* slot
* language
* current state
* latency

Example:

```python
{
  "intent": "booking",
  "doctor": "Dr. Rao",
  "slot": None,
  "language": "en",
  "state": "AWAITING_SLOT"
}
```

---

# Folder Structure

```text
backend/
│
├── app/
│   ├── api/
│   │   └── audio_ws.py
│   │
│   ├── services/
│   │   ├── stt_service.py
│   │   ├── llm_service.py
│   │   └── language_detector.py
│   │
│   ├── tools/
│   │   ├── get_slots.py
│   │   └── book_appointment.py
│   │
│   ├── memory/
│   │   └── memory_manager.py
│   │
│   └── main.py
│
└── requirements.txt


frontend/
│
├── app/
│   └── page.tsx
│
└── package.json
```

---

# Installation

## Backend Setup

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create `.env` inside backend folder:

```env
DEEPGRAM_API_KEY=your_deepgram_api_key
GROQ_API_KEY=your_groq_api_key
```

---

# Run Backend

```bash
uvicorn app.main:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

---

# Frontend Setup

```bash
npm install
npm run dev
```

Frontend runs on:

```text
http://localhost:3000
```

---

# APIs Used

## Deepgram API

Used for:

* Speech-to-Text transcription

## Groq API

Used for:

* Conversational LLM responses

Model:

```text
llama-3.1-8b-instant
```

---

# Challenges Faced

## Real-Time Audio Streaming

Initially attempted:

* realtime websocket streaming

Issues:

* codec mismatches
* browser MediaRecorder inconsistencies
* websocket timing issues

Final solution:

* buffered audio blob upload

---

## Multilingual Output Instability

Small open-source LLMs occasionally mixed languages unexpectedly.

Solution:

* hard language constraints
* deterministic temperature
* Unicode validation layer

---

## Conversational Orchestration

Originally relied heavily on LLM reasoning.

Problem:

* inconsistent workflow transitions

Final solution:

* backend state machine orchestration
* LLM only used for response generation

---

# Future Improvements

* Real database integration
* Actual appointment persistence
* Authentication
* Doctor management dashboard
* Streaming TTS
* Real-time audio streaming optimization
* Calendar integration
* SMS/email notifications
* Retrieval-Augmented Generation (RAG)

---

# Sample Conversation

```text
User: Book an appointment

AI: Which doctor would you like to consult?

User: Doctor Rao

AI: Available slots for Dr. Rao are:
10:00 AM, 11:00 AM, 2:00 PM, 5:00 PM

User: Book for 5PM

AI: Appointment booked with Dr. Rao at 5:00 PM
```

---

# Key Learnings

* WebSocket communication
* Real-time voice systems
* STT pipelines
* LLM orchestration
* Conversational memory systems
* State-machine based AI agents
* Frontend-backend synchronization
* AI latency optimization

---

# Conclusion

This project demonstrates how modern AI systems can combine:

* Speech recognition
* Large Language Models
* Memory systems
* Tool orchestration
* Voice interaction

to build practical real-world conversational AI assistants.
