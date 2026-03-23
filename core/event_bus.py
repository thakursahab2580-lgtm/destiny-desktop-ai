import threading
from queue import Queue, Empty
from enum import Enum
from dataclasses import dataclass
from typing import Callable, Dict, List, Any
import time


class EventType(Enum):
    WAKE_WORD_DETECTED = "wake_word_detected"
    TTS_START = "tts_start"
    TTS_END = "tts_end"


@dataclass
class Event:
    type: EventType
    data: Any
    timestamp: float
    source: str


class EventBus:

    def __init__(self):
        self._subscribers: Dict[EventType, List[Callable]] = {}
        self._queue = Queue()
        self._running = False

    def subscribe(self, event_type: EventType, callback: Callable):
        self._subscribers.setdefault(event_type, []).append(callback)

    def publish(self, event: Event):
        self._queue.put(event)

    def start(self):
        self._running = True
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while self._running:
            try:
                event = self._queue.get(timeout=0.1)
                for callback in self._subscribers.get(event.type, []):
                    callback(event)
            except Empty:
                continue

    def stop(self):
        self._running = False
