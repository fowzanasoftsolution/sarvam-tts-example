# Sarvam TTS Healthcare Agent

This project implements a voice-based healthcare agent using LiveKit and Sarvam AI models (Sarvam 1B LLM, Saaras v3 STT, Bulbul v3 TTS).

## Features

- **Voice Interaction**: Real-time voice conversation with low latency.
- **Sarvam AI Integration**:
  - **LLM**: Sarvam-1B (optimized for Indian languages/context).
  - **STT**: Saaras v3 (Speech-to-Text).
  - **TTS**: Bulbul v3 (Text-to-Speech) with the "priya" voice.
- **Healthcare Capabilities**:
  - Appointment scheduling.
  - Medication reminders and follow-up data collection.
  - Empathetic and professional persona.

## Prerequisites

- Python 3.9+
- A LiveKit Cloud project or self-hosted instance.
- A Sarvam AI API Key.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/fowzanasoftsolution/sarvam-tts-example.git
    cd sarvam-tts-example
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  **Set up environment variables:**
    Copy the template file to `.env`:
    ```bash
    cp .env.template .env
    ```

2.  **Edit `.env` and fill in your API keys:**
    ```env
    LIVEKIT_URL=wss://your-livekit-url
    LIVEKIT_API_KEY=your-api-key
    LIVEKIT_API_SECRET=your-api-secret
    SARVAM_API_KEY=your-sarvam-api-key
    ```

## Usage

To start the agent in development mode:

```bash
python healthcare_agent.py dev
```

This will connect the agent to your LiveKit room. You can then join the room using a LiveKit client frontend to interact with the agent.

## Project Structure

- `healthcare_agent.py`: Main agent entry point and logic.
- `requirements.txt`: Python dependencies.
- `.env.template`: Template for environment variables.
- `repro_sarvam.py` & `repro_sarvam_2.py`: Reproduction scripts for testing Sarvam integration.
