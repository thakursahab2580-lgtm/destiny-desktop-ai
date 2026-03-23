import pyttsx3
import threading
import queue
import time
from core.event_bus import Event, EventType
from utils.logger import logger


class TextToSpeech:

    def __init__(self, event_bus):
        self.event_bus = event_bus

        self.engine = pyttsx3.init()

        voices = self.engine.getProperty("voices")

        # Force female voice (Zira on Windows)
        for voice in voices:
            if "zira" in voice.name.lower():
                self.engine.setProperty("voice", voice.id)
                break

        self.engine.setProperty("rate", 175)
        self.engine.setProperty("volume", 1.0)

        self.queue = queue.Queue()
        self.thread = threading.Thread(target=self._run_loop, daemon=True)
        self.thread.start()

    def speak(self, text: str):
        self.queue.put(text)

    def _run_loop(self):
        while True:
            text = self.queue.get()

            logger.info(f"TTS: {text}")

            self.event_bus.publish(
                Event(EventType.TTS_START, {"text": text}, time.time(), "tts")
            )

            self.engine.say(text)
            self.engine.runAndWait()

            self.event_bus.publish(
                Event(EventType.TTS_END, {}, time.time(), "tts")
            )

            self.queue.task_done()
