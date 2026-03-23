import threading
import random
import time
from core.event_bus import EventType
from utils.logger import logger


class DestinyAssistant:

    def __init__(self, event_bus, stt, tts, executor, state_manager=None):
        self.event_bus = event_bus
        self.stt = stt
        self.tts = tts
        self.executor = executor
        self.state_manager = state_manager

        self.processing = False
        self.is_speaking = False

        # Subscribe to events
        self.event_bus.subscribe(EventType.WAKE_WORD_DETECTED, self.handle_wake)
        self.event_bus.subscribe(EventType.TTS_START, self.on_tts_start)
        self.event_bus.subscribe(EventType.TTS_END, self.on_tts_end)

    # ---------------------------------
    # GUI State Helper
    # ---------------------------------

    def set_state(self, state):
        if self.state_manager:
            self.state_manager.set_state(state)

    # ---------------------------------
    # TTS Events
    # ---------------------------------

    def on_tts_start(self, event):
        self.is_speaking = True
        self.set_state("speaking")

    def on_tts_end(self, event):
        self.is_speaking = False
        self.set_state("idle")

    # ---------------------------------
    # Wake Word Handler
    # ---------------------------------

    def handle_wake(self, event):

        if self.processing:
            return

        self.processing = True

        wake_lines = [
            "Hi boss. Missed me?",
            "Yes boss. I'm listening.",
            "I'm here, Sir.",
            "You called?",
            "Yes boss?",
            "What do you need?",
            "At your service."
        ]

        # Speaking state will be triggered by TTS_START event
        self.tts.speak(random.choice(wake_lines))

        # Start processing in separate thread
        threading.Thread(target=self.process, daemon=True).start()

    # ---------------------------------
    # Main Command Processing
    # ---------------------------------

    def process(self):
        try:
            # Wait until greeting finishes
            while self.is_speaking:
                time.sleep(0.1)

            # Echo shield delay
            time.sleep(0.7)

            # Listening state
            self.set_state("listening")
            logger.info("Listening for single command...")

            command = self.stt.listen()

            if not command:
                self.set_state("speaking")
                self.tts.speak("I didn't catch that, boss.")
                return

            logger.info(f"User said: {command}")

            # Thinking state
            self.set_state("thinking")
            response = self.executor.execute(command)

            # Speaking state
            self.set_state("speaking")
            self.tts.speak(response)

        except Exception as e:
            logger.error(f"Processing error: {e}")
            self.set_state("speaking")
            self.tts.speak("Something went wrong.")

        finally:
            self.processing = False
