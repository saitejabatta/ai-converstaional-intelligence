# 🧠 Agentic AI Meeting Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![AI](https://img.shields.io/badge/AI-Agentic%20Workflows-purple)
![NLP](https://img.shields.io/badge/NLP-Transformers-green)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange)
![License](https://img.shields.io/badge/License-MIT-red)
![Backend](https://img.shields.io/badge/Backend-Python-black)
![Models](https://img.shields.io/badge/Models-Deepgram%20%7C%20RoBERTa-blueviolet)

> Enterprise-grade AI-powered conversational intelligence platform for meeting analysis, emotional intelligence, burnout detection, and future agentic AI workflows.

---

# 🚀 Project Overview

Modern organizations generate massive amounts of conversational data through:
- engineering meetings
- sprint planning
- standups
- executive reviews
- customer escalation calls
- operational discussions

Most meeting tools stop at:
- transcription
- summaries
- keyword extraction

This platform goes much further.

The goal is to transform raw meetings into:
# Organizational Intelligence

using:
- AI transcription
- emotion detection
- sentiment analysis
- temporal conversational intelligence
- meeting health analytics
- future agentic AI reasoning systems

---

# 🏗️ AI Pipeline Architecture

```mermaid
flowchart TD

A[🎙️ Audio Input]
--> B[🧠 Deepgram Nova-3]

B --> C[📄 Transcript]

C --> D[🧩 Semantic Chunking]

D --> E[😊 Emotion Intelligence]

D --> F[📊 Sentiment Intelligence]

E --> G[📈 Temporal Analysis]

F --> G

G --> H[⚠️ Meeting Health Engine]

H --> I[🤖 Future AI Agents]

H --> J[📉 Burnout Detection]

H --> K[🏢 Organizational Intelligence]
```

---

# 🔥 What Makes This Different?

Most AI meeting tools focus only on:
- speech-to-text
- summaries
- searchable transcripts

This platform focuses on:
- emotional intelligence
- temporal conversational analysis
- burnout detection
- operational stress analysis
- collaboration quality
- conflict escalation
- AI reasoning systems
- organizational behavior analytics

The system is designed to evolve into:
# Agentic Conversational Intelligence Infrastructure

---

# 🚀 Current Features

| Feature | Status |
|---|---|
| Audio Transcription | ✅ |
| Semantic Chunking | ✅ |
| Emotion Analysis | ✅ |
| Sentiment Analysis | ✅ |
| Meeting Health Scoring | ✅ |
| Temporal Analysis | ✅ |
| Burnout Signal Detection | ✅ |
| Multi-Stage AI Pipeline | ✅ |
| Agentic AI Foundation | 🚧 |
| Real-Time Analysis | 🚧 |
| RAG Integration | 🚧 |
| Executive AI Agents | 🚧 |

---

# 🧠 AI Models Used

| Layer | Model | Purpose |
|---|---|---|
| Transcription | Deepgram Nova-3 | Enterprise speech-to-text |
| Emotion Analysis | GoEmotions RoBERTa | Conversational emotion detection |
| Sentiment Analysis | RoBERTa Sentiment | Sentiment polarity analysis |
| Future Reasoning Layer | Claude + LangGraph | Agentic organizational reasoning |

---

# 🧩 System Architecture Breakdown

---

# 1️⃣ Audio Transcription Layer

## Technology
- Deepgram Nova-3

## Purpose
Convert raw meeting audio into high-quality enterprise transcripts.

## Why Deepgram?
Deepgram Nova-3 was selected because it provides:
- enterprise-grade transcription quality
- strong conversational understanding
- scalable APIs
- low latency
- production-ready infrastructure

## Output Example

```json
{
  "transcript": "Meeting transcript...",
  "metadata": {
    "language": "en",
    "duration": "future support"
  }
}
```

---

# 2️⃣ Semantic Chunking Layer

## Purpose
Large meetings cannot be analyzed reliably as one giant text block.

This layer divides meetings into semantically meaningful conversational chunks.

## Why Chunking Matters

Without chunking:
- emotional context becomes diluted
- transformer models lose temporal structure
- large conversations produce unrealistic outputs

## Current Strategy
- paragraph-based semantic chunking

## Future Improvements
- speaker-aware chunking
- timestamp segmentation
- topic-aware chunking
- sliding context windows

---

# 3️⃣ Emotion Intelligence Layer

## Technology
- GoEmotions RoBERTa
- HuggingFace Transformers

## Purpose
Detect nuanced emotional signals within conversations.

## Emotions Detected
- annoyance
- frustration
- optimism
- approval
- disappointment
- concern
- nervousness
- gratitude
- emotional stress

## Why Emotion Detection Matters

Meetings often contain hidden organizational signals:
- burnout
- tension
- disengagement
- leadership pressure
- morale decline
- collaboration recovery

Traditional sentiment analysis cannot capture this nuance.

---

# 4️⃣ Sentiment Intelligence Layer

## Technology
- RoBERTa Sentiment Model

## Purpose
Analyze overall conversational polarity:
- positive
- negative
- neutral

## Why Sentiment Alone Is Not Enough

A sentence may appear neutral while still expressing:
- stress
- emotional fatigue
- operational pressure
- concern

This is why:
# emotion + sentiment fusion
is required.

---

# 5️⃣ Temporal Conversational Intelligence

## Purpose
Meetings evolve emotionally over time.

This layer analyzes:
- emotional progression
- sentiment shifts
- tension spikes
- collaboration recovery
- operational escalation

## Example Emotional Flow

```text
Start   → stress & concern
Middle  → frustration & conflict
Peak    → escalation & pressure
End     → cautious collaboration
```

This is significantly more advanced than static summaries.

---

# 6️⃣ Meeting Health Scoring Engine

## Purpose
Generate explainable organizational intelligence metrics.

## Current Metrics
- meeting health score
- risk level
- dominant emotions
- negative chunk ratio
- positive chunk ratio

## Example Output

```json
{
  "meeting_health": 45,
  "risk_level": "high",
  "negative_chunks": 7,
  "positive_chunks": 3,
  "dominant_emotion": "stress"
}
```

## Long-Term Goal

Build AI systems capable of detecting:
- burnout risk
- operational instability
- leadership pressure
- collaboration decline
- morale recovery
- organizational stress patterns

---

# 🤖 Future Agentic AI Layer

## Planned Technologies
- LangGraph
- Claude API
- Vector Databases
- RAG Pipelines
- PostgreSQL + pgvector

## Future Capabilities
- conversational memory
- AI meeting agents
- executive intelligence systems
- organizational reasoning
- proactive operational recommendations

## Example Future Insight

```text
Repeated references to unsustainable workload,
security incidents, and reduced engagement
suggest elevated burnout risk across engineering teams.
```

---

# 📊 Example Meeting Intelligence Output

```json
{
  "meeting_health": 45,
  "risk_level": "high",
  "dominant_emotion": "stress",
  "negative_chunks": 7,
  "positive_chunks": 3,
  "burnout_risk": 82,
  "conflict_intensity": 74,
  "positive_recovery_detected": true
}
```

---

# 📂 Project Structure

```text
meeting-intelligence-platform/
│
├── backend/
│   ├── app/
│   │   ├── services/
│   │   │   ├── transcription_service.py
│   │   │   ├── chunking_service.py
│   │   │   ├── emotion_service.py
│   │   │   ├── sentiment_service.py
│   │   │   ├── health_service.py
│   │   │   └── meeting_analysis_service.py
│   │   │
│   │   ├── agents/
│   │   ├── database/
│   │   ├── models/
│   │   └── api/
│   │
│   ├── test_transcription.py
│   ├── test_emotion.py
│   ├── test_sentiment.py
│   └── test_health.py
│
├── uploads/
├── outputs/
├── notebooks/
└── README.md
```

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone <your_repo_url>
cd meeting-intelligence-platform
```

---

## 2️⃣ Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r backend/requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Create:

```text
backend/.env
```

Add:

```env
DEEPGRAM_API_KEY=your_api_key_here
```

---

# ▶️ Running Tests

## 🎙️ Transcription Test

```bash
python backend/test_transcription.py
```

---

## 😊 Emotion Analysis Test

```bash
python backend/test_emotion.py
```

---

## 📊 Sentiment Analysis Test

```bash
python backend/test_sentiment.py
```

---

## ⚠️ Meeting Intelligence Test

```bash
python backend/test_health.py
```

---

# 🧪 Research & Engineering Challenges Explored

This project explores several advanced AI engineering challenges:

- long-context conversational analysis
- semantic segmentation
- temporal emotional intelligence
- enterprise NLP pipelines
- organizational behavior analytics
- conversational AI systems
- scalable multi-stage AI architecture
- future agentic reasoning systems

---

# 🛣️ Future Roadmap

## Phase 1
- ✅ AI transcription
- ✅ emotion analysis
- ✅ sentiment analysis
- ✅ meeting health scoring

---

## Phase 2
- 🚧 FastAPI backend APIs
- 🚧 PostgreSQL integration
- 🚧 vector database support
- 🚧 frontend dashboard

---

## Phase 3
- 🚧 LangGraph agent workflows
- 🚧 conversational memory
- 🚧 executive AI assistants
- 🚧 RAG-powered querying

---

## Phase 4
- 🚧 Real-time meeting intelligence
- 🚧 predictive burnout analytics
- 🚧 autonomous AI meeting agents
- 🚧 organizational memory systems

---

# 👨‍💻 Author

## Sai Teja Batta

MS in Data Science  
University of North Texas

---

# ⭐ Vision

The long-term vision of this project is to build:
# AI systems capable of understanding organizational behavior through conversations.

This project is an early step toward:
- conversational organizational intelligence
- emotionally aware AI systems
- enterprise AI reasoning infrastructure
- agentic workplace intelligence platforms