import subprocess
import difflib
from datetime import datetime
from brain.llm import LocalLLM


class CommandExecutor:

    def __init__(self):
        self.llm = LocalLLM()

    def execute(self, text: str) -> str:

        text = text.lower().strip()

        # =========================
        # SYSTEM COMMANDS (FAST)
        # =========================

        # TIME
        if any(word in text for word in [
            "time",
            "what time",
            "current time",
            "time now"
        ]):
            return f"It's {datetime.now().strftime('%I:%M %p')}."

        # DATE
        if "date" in text or "today" in text:
            return f"Today is {datetime.now().strftime('%A, %B %d, %Y')}."

        # OPEN APPS
        app_map = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe"
        }

        for app_name, executable in app_map.items():

            # Direct match
            if app_name in text:
                subprocess.Popen([executable])
                return f"Opening {app_name}. Try to keep up."

            # Fuzzy match (handles STT mistakes)
            for word in text.split():
                similarity = difflib.SequenceMatcher(None, word, app_name).ratio()
                if similarity > 0.6:
                    subprocess.Popen([executable])
                    return f"I think you meant {app_name}. Opening it now."

        # =========================
        # LLM FALLBACK (SMART)
        # =========================

        return self.llm.ask(text)
