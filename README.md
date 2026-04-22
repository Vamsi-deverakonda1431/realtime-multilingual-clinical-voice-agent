# Real-Time Multilingual Voice AI Agent for Clinical Appointment Booking

## Overview

This project implements a real-time multilingual voice AI agent that can manage clinical appointments through natural conversations.

The system supports:

- Appointment booking  
- Appointment rescheduling  
- Appointment cancellation  
- Conflict detection and alternative slot suggestions  
- Multilingual interactions (English, Hindi, Tamil)  
- Session memory for contextual continuity  
- Outbound campaign architecture (design-ready)  

The architecture is designed around low-latency tool orchestration with a target response latency under **450ms**.

---

## Tech Stack

### Backend
- Python
- FastAPI

### AI / Agent Components
- Language Detection
- Agent Orchestrator
- Tool Calling
- Scheduling Engine

### Memory
- File-backed session memory (Redis-compatible abstraction for production)

### Storage
- JSON-based session persistence
- In-memory scheduling dataset

---

## System Architecture

Voice pipeline:

```text
User Voice
↓
Speech-to-Text
↓
Language Detection
↓
Agent Orchestrator
├── Session Memory
├── Appointment Tools
└── Conflict Resolver
↓
Text-to-Speech
↓
Audio Response
```

Architecture diagram is included in:

```text
docs/architecture.png
```

---

## Project Structure

```text
backend/
agent/
memory/
services/
scheduler/
docs/
latency_logs/
```

---

## Core Components

### Speech-to-Text Layer
Processes user voice input into text.

---

### Language Detection
Detects:
- English
- Hindi
- Tamil

Language preference can be carried across sessions.

---

### Agent Orchestration
The agent performs:

- Intent recognition  
- Tool selection  
- Conflict checking  
- Appointment action execution  

Example reasoning trace:

```json
Input:
"book appointment"

Trace:
Intent -> booking
Tool Selected -> book_appointment
Conflict Check -> passed
Action -> booking confirmed
```

---

## Tool Calling

Implemented tools:

- `check_availability()`
- `book_appointment()`
- `cancel_appointment()`

Tool calls are dynamically selected by agent logic.

---

## Appointment Conflict Logic

Prevents:

- Double booking  
- Invalid slots  
- Past-time selections  

Provides alternatives when conflicts occur.

Example:

```text
Requested slot unavailable.
Alternative slots:
2:00 PM
4:00 PM
```

---

## Memory Design

Two-level memory architecture:

### Session Memory
Stores:

- Current conversation context  
- Pending intent  
- Last action taken  

Example:

```json
{
 "last_intent":"booking",
 "doctor":"cardiologist"
}
```

Demo uses file-backed persistence.

Production-ready interface supports Redis-backed memory with TTL.

---

## Multilingual Handling

Example supported requests:

English:
```text
Book appointment tomorrow
```

Hindi:
```text
अपॉइंटमेंट
```

Tamil:
```text
பதிவு
```

---

## API Examples

Check availability:

```http
GET /availability
```

Agent request:

```http
GET /agent?query=book appointment
```

---

## Latency Breakdown

Measured latency:

| Stage | Latency |
|------|---------|
| STT | 120 ms |
| Agent reasoning | 140 ms |
| Tool call | 45 ms |
| TTS | 95 ms |

Total:

```text
400 ms
```

Target:

```text
< 450 ms
```

Latency logs:

```text
latency_logs/metrics.csv
```

---

## Performance Optimizations

- Modular tool routing  
- Lightweight intent logic  
- Memory abstraction separation  
- Low-overhead scheduling engine  
- FastAPI for low-latency APIs

---

## Outbound Campaign Mode (Architecture Ready)

Designed for:

- Appointment reminders  
- Follow-up check-ins  
- Reschedule requests  

Example flow:

```text
Reminder Call
↓
Patient Response
↓
Agent Handles Reschedule / Reject
```

---

## Tradeoffs

For MVP demonstration:

- Scheduling uses simulated dataset  
- Multilingual routing uses keyword + language fallback logic  
- File-backed persistence used instead of live Redis deployment  
- Telephony layer not integrated in demo

---

## Known Limitations

- No production telephony integration
- No streaming STT/TTS implementation in demo
- Limited doctor dataset
- Multilingual intent parsing can be extended using full LLM inference

---

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
python -m uvicorn backend.main:app
```

---

## Bonus Features Included

- Session memory abstraction  
- Redis-compatible memory interface  
- Conflict handling  
- Modular scalable architecture

---

## Submission Deliverables

Included:

- GitHub repository  
- Architecture diagram  
- Latency logs  
- Demo-ready implementation
