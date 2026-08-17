# Enterprise Multilingual Voice AI Agent (Motor Insurance)

An event-driven, low-latency, real-time voice AI assistant for motor insurance policy evaluation and recommendations. Built with **FastAPI**, **Pipecat**, **Deepgram**, **OpenAI GPT-4o**, and **Twilio WebSockets**.

---

## 📌 Architecture Overview

The system is designed with a **decoupled, layered architecture** to ensure strict separation of concerns, maintainability, and deterministic business logic execution:

* **`app/core/`**: Global configuration and environment settings.
* **`app/domain/`**: Pure business logic, insurance policy models, and system prompts.
* **`app/pipeline/`**: Pipecat audio graph (STT, LLM, TTS, WebSocket transports).
* **`app/sessions/`**: Decoupled persistence layer and transcript logger.
* **`app/telephony/`**: FastAPI routes and Twilio webhook handlers.
* **`app/main.py`**: FastAPI application entry point.
* **`storage/`**: Local transcript storage (JSON).
* **`tests/`**: Automated unit and integration test suites.

### Core Components

1. **Telephony Layer**: Handles incoming call webhooks from Twilio. Returns TwiML containing `<Connect><Stream>` to upgrade the call to a bidirectional, low-latency WebSocket connection (`/ws`).
2. **AI Pipeline**:
   * **STT (Speech-to-Text):** Deepgram `nova-2-general` with `language="multi"` for real-time multilingual recognition across English, Hindi, Marathi, Tamil, and Kannada.
   * **LLM (Reasoning):** OpenAI `gpt-4o` guided by domain-specific system prompts.
   * **TTS (Text-to-Speech):** OpenAI TTS (`alloy` voice) streaming audio frames back through the WebSocket.
3. **Domain Logic**: Decoupled policy rules and data models (`InsuranceService`) ensuring business logic is isolated and fully testable without requiring live audio.
4. **Persistence Layer**: Custom `SessionLogger` frame processor that intercepts conversation turns and writes structured, timestamped JSON transcripts.

---

## 🛠️ Prerequisites

* **Python:** 3.12+
* **Package Manager:** `uv` (recommended) or `pip`
* **API Keys Required:**
  * OpenAI API Key (`OPENAI_API_KEY`)
  * Deepgram API Key (`DEEPGRAM_API_KEY`)
  * Twilio Account Credentials (`TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_PHONE_NUMBER`)

---

## ⚙️ Environment Configuration

Create a `.env` file in the project root directory:

```env
# Application Settings
SERVER_URL=your-tunnel-subdomain.free.pinggy.net

# API Keys
OPENAI_API_KEY=your_openai_api_key
DEEPGRAM_API_KEY=your_deepgram_api_key

# Twilio Configuration
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+1XXXXXXXXXX
```

---

## 🚀 Getting Started

### 1. Installation

Using `uv` (recommended):

```bash
# Clone the repository
git clone https://github.com/KalappaKanchagara/enterprise-voice-bot.git
cd enterprise-voice-bot

# Install dependencies from lockfile
uv sync
```

### 2. Running Automated Tests

Run the automated test suite to verify business rules and webhook routing:

```bash
uv run pytest
```

### 3. Running the Server Locally

Start the FastAPI application with Uvicorn:

```bash
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

---

## 🌐 Telephony & Webhook Setup

1. **Expose Local Server**: Start a tunnel to expose port 8000 (e.g., using Pinggy).

   ```bash
   ssh -p 443 -R0:localhost:8000 free.pinggy.online
   ```

2. **Configure Twilio**:
   * Go to **Twilio Console > Phone Numbers > Active Numbers**.
   * Under **A CALL COMES IN**, select **Webhook (HTTP POST)**.
   * Enter your tunnel URL: `https://<your-tunnel-url>/incoming-call`

---

## 🐳 Docker Deployment

### Run with Docker Compose

```bash
# Build and start the container
docker compose up --build

# Run in background
docker compose up -d

# Stop container
docker compose down
```

### Build Docker Image Manually

```bash
docker build -t enterprise-voice-bot .
docker run -p 8000:8000 --env-file .env enterprise-voice-bot
```

---

## 🧪 Test Suite Details

| Test File | Target Module | Scope |
|---|---|---|
| `tests/test_insurance_rules.py` | `app.domain.insurance_service` | Evaluates deterministic policy selection logic (Comprehensive, Zero-Dep, Third-Party). |
| `tests/test_telephony_routes.py` | `app.telephony.twilio_router` | Asserts `/incoming-call` returns valid TwiML XML with correct WebSocket endpoint stream parameters. |

---

## 📄 License

This project is licensed under the MIT License.