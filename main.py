import os
import sys
import threading

from dotenv import load_dotenv
load_dotenv()

from PyQt6.QtWidgets import QApplication

# -----------------------------
# GUI
# -----------------------------
from gui.hologram import HologramOrb
from gui.state_manager import AssistantState
from gui.destiny_window import DestinyWindow

# -----------------------------
# Backend
# -----------------------------
from core.event_bus import EventBus
from core.assistant import DestinyAssistant
from audio.stt import SpeechToText
from audio.tts import TextToSpeech
from audio.wake_word import WakeWordDetector
from execution.executor import CommandExecutor
from utils.logger import logger


class DestinyApp:

    def __init__(self):

        # ---------------------------------
        # Qt Application
        # ---------------------------------
        self.app = QApplication(sys.argv)
        self.app.setQuitOnLastWindowClosed(False)

        # ---------------------------------
        # State Manager
        # ---------------------------------
        self.state_manager = AssistantState()

        # ---------------------------------
        # GUI Setup
        # ---------------------------------
        self.orb = HologramOrb()
        self.window = DestinyWindow(self.orb)

        # CRITICAL: Show after full setup
        self.window.show()

        # Center window AFTER show()
        screen = self.app.primaryScreen().geometry()
        self.window.move(
            (screen.width() - self.window.width()) // 2,
            (screen.height() - self.window.height()) // 2
        )

        # Connect state signals directly to orb
        self.state_manager.state_changed.connect(self.orb.set_state)
        self.state_manager.mic_level_changed.connect(self.orb.update_mic_level)

        # ---------------------------------
        # Backend Setup
        # ---------------------------------
        self.event_bus = EventBus()
        self.event_bus.start()

        self.stt = SpeechToText(self.state_manager)
        self.tts = TextToSpeech(self.event_bus)
        self.executor = CommandExecutor()

        self.assistant = DestinyAssistant(
            event_bus=self.event_bus,
            stt=self.stt,
            tts=self.tts,
            executor=self.executor,
            state_manager=self.state_manager
        )

        self.wake_word = WakeWordDetector(self.event_bus)

        # ---------------------------------
        # Backend Thread
        # ---------------------------------
        self.backend_thread = threading.Thread(
            target=self.start_backend,
            daemon=True
        )
        self.backend_thread.start()

        logger.info("Destiny GUI container started successfully.")

    # ---------------------------------
    # Backend Entry
    # ---------------------------------
    def start_backend(self):
        try:
            access_key = os.getenv("PORCUPINE_ACCESS_KEY")

            if not access_key:
                logger.error("PORCUPINE_ACCESS_KEY not found.")
                return

            logger.info("Porcupine access key loaded successfully.")
            self.wake_word.start()

        except Exception as e:
            logger.error(f"Backend crashed: {e}")

    # ---------------------------------
    # Run Application
    # ---------------------------------
    def run(self):
        sys.exit(self.app.exec())


# --------------------------------------
# Entry Point
# --------------------------------------
if __name__ == "__main__":
    destiny = DestinyApp()
    destiny.run()