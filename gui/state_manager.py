from PyQt6.QtCore import QObject, pyqtSignal


class AssistantState(QObject):
    state_changed = pyqtSignal(str)
    mic_level_changed = pyqtSignal(float)

    def __init__(self):
        super().__init__()
        self._state = "idle"
        self._mic_level = 0.0

    # ---------------------------------
    # STATE MANAGEMENT
    # ---------------------------------
    def set_state(self, new_state: str):
        if new_state != self._state:
            self._state = new_state
            self.state_changed.emit(new_state)

    def get_state(self) -> str:
        return self._state

    # ---------------------------------
    # MICROPHONE LEVEL MANAGEMENT
    # ---------------------------------
    def emit_mic_level(self, level: float):
        try:
            clamped = max(0.0, min(1.0, float(level)))
        except (ValueError, TypeError):
            return

        if clamped != self._mic_level:
            self._mic_level = clamped
            self.mic_level_changed.emit(clamped)

    def get_mic_level(self) -> float:
        return self._mic_level