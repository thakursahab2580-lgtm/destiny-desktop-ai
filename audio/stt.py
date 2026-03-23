import json
import time
import pyaudio
import numpy as np
from vosk import Model, KaldiRecognizer
from config import Config
import numpy as np
from utils.logger import logger


class SpeechToText:

    def __init__(self, state_manager=None):
        logger.info("Loading Vosk model...")
        self.model = Model(Config.VOSK_MODEL_PATH)
        logger.info("Vosk loaded.")

        self.state_manager = state_manager

    # ---------------------------------
    # Listen With Real Mic Amplitude
    # ---------------------------------
    def listen(self):

        recognizer = KaldiRecognizer(self.model, Config.SAMPLE_RATE)

        pa = pyaudio.PyAudio()
        stream = pa.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=Config.SAMPLE_RATE,
            input=True,
            frames_per_buffer=4000
        )

        stream.start_stream()
        logger.info("Listening...")

        start_time = time.time()
        final_text = ""

        try:
            while True:

                data = stream.read(4000, exception_on_overflow=False)

                # ----------------------------
                # 🎙 Real Mic Amplitude
                # ----------------------------
                audio_data = np.frombuffer(data, dtype=np.int16)

                if len(audio_data) > 0:
                    rms = np.sqrt(np.mean(audio_data ** 2)) / 32768
                    rms = min(max(rms, 0), 1)

                    if self.state_manager:
                        self.state_manager.emit_mic_level(rms)

                # ----------------------------
                # Feed to recognizer
                # ----------------------------
                if recognizer.AcceptWaveform(data):
                    result = json.loads(recognizer.Result())
                    final_text = result.get("text", "")
                    if final_text:
                        break

                # Timeout
                if time.time() - start_time > Config.MAIN_LISTEN_TIMEOUT:
                    result = json.loads(recognizer.FinalResult())
                    final_text = result.get("text", "")
                    break

            return final_text.strip()

        except Exception as e:
            logger.error(f"STT error: {e}")
            return ""

        finally:
            stream.stop_stream()
            stream.close()
            pa.terminate()

            # Reset waveform
            if self.state_manager:
                self.state_manager.emit_mic_level(0)
