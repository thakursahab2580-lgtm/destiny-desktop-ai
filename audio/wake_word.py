import struct
import threading
import time
import pvporcupine
import pyaudio
from config import Config
from core.event_bus import Event, EventType
from utils.logger import logger


class WakeWordDetector:

    def __init__(self, event_bus):
        self.event_bus = event_bus
        self.running = False

    def start(self):
        if not Config.PORCUPINE_ACCESS_KEY:
            logger.error("Porcupine access key missing")
            return

        self.porcupine = pvporcupine.create(
            access_key=Config.PORCUPINE_ACCESS_KEY,
            keyword_paths=[Config.WAKE_WORD_PATH],
            sensitivities=[Config.WAKE_WORD_SENSITIVITY]
        )

        self.pa = pyaudio.PyAudio()

        self.audio_stream = self.pa.open(
            rate=self.porcupine.sample_rate,
            channels=1,
            format=pyaudio.paInt16,
            input=True,
            frames_per_buffer=self.porcupine.frame_length
        )

        self.running = True
        threading.Thread(target=self._loop, daemon=True).start()

        logger.info("Wake word 'Destiny' active.")

    def _loop(self):
        while self.running:
            pcm = self.audio_stream.read(
                self.porcupine.frame_length,
                exception_on_overflow=False
            )

            pcm = struct.unpack_from(
                "h" * self.porcupine.frame_length,
                pcm
            )

            if self.porcupine.process(pcm) >= 0:
                logger.info("Wake word detected")
                self.event_bus.publish(
                    Event(
                        EventType.WAKE_WORD_DETECTED,
                        {},
                        time.time(),
                        "wake_word"
                    )
                )
                time.sleep(1)

    def stop(self):
        self.running = False
        self.audio_stream.close()
        self.pa.terminate()
        self.porcupine.delete()
