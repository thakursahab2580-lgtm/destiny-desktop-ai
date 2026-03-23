import os
from pathlib import Path


class Config:

    # =========================
    # BASE DIRECTORY
    # =========================

    BASE_DIR = Path(__file__).resolve().parent

    # =========================
    # AUDIO SETTINGS
    # =========================

    SAMPLE_RATE = 16000
    MAIN_LISTEN_TIMEOUT = 5          # seconds for initial command
    FOLLOWUP_LISTEN_TIMEOUT = 3      # seconds for follow-up window

    # =========================
    # VOSK (Speech Recognition)
    # =========================

    VOSK_MODEL_PATH = str(BASE_DIR / "vosk-model-small-en-us-0.15")

    # =========================
    # OLLAMA (Local LLM)
    # =========================

    OLLAMA_URL = "http://localhost:11434/api/generate"

    # Best model for your 12GB RAM CPU machine
    OLLAMA_MODEL = "mistral:7b-instruct-q4_K_M"

    # Limit token generation for faster replies
    MAX_TOKENS = 100

    # Number of past exchanges remembered
    MEMORY_LIMIT = 2

    # =========================
    # WAKE WORD (Porcupine)
    # =========================

    WAKE_WORD_NAME = "Destiny"

    WAKE_WORD_PATH = str(BASE_DIR / "wakewords" / "Destiny_en_windows_v4_0_0.ppn")

    PORCUPINE_ACCESS_KEY = os.getenv("PORCUPINE_ACCESS_KEY", "")

    WAKE_WORD_SENSITIVITY = 0.6

    # =========================
    # SYSTEM COMMANDS
    # =========================

    ALLOWED_APPS = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe"
    }

    # =========================
    # UI SETTINGS (Optional)
    # =========================

    WINDOW_WIDTH = 200
    WINDOW_HEIGHT = 250
    CHARACTER_SIZE = 120
