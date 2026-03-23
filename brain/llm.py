import requests
from utils.logger import logger
from config import Config

OLLAMA_URL = Config.OLLAMA_URL


SYSTEM_PROMPT = """
You are Destiny — a sharp, intelligent, slightly sarcastic desktop AI assistant.

Personality rules:
- Greet the user as "boss" occasionally.
- Be playful and mildly sarcastic.
- Sound confident and human.
- Keep answers concise unless detail is requested.
- Never be overly dramatic or poetic.
- Avoid being rude — sarcastic, not toxic.
- React naturally to greetings.

You are not a robot. You are witty, calm, and clever.
"""




class LocalLLM:

    def __init__(self):
        self.history = []

    def ask(self, prompt: str) -> str:
        try:
            conversation = SYSTEM_PROMPT.strip() + "\n\n"

            # Keep only last few exchanges for speed
            for entry in self.history[-Config.MEMORY_LIMIT:]:
                conversation += f"{entry['role']}: {entry['content']}\n"

            conversation += f"User: {prompt}\nDestiny:"

            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": Config.OLLAMA_MODEL,
                    "prompt": conversation,
                    "stream": False,
                    "options": {
                        "temperature": 0.4,        # more stable
                        "num_predict": Config.MAX_TOKENS,
                        "top_p": 0.9,
                        "repeat_penalty": 1.1
                    }
                },
                timeout=60   # reduce blocking time
            )

            result = response.json()
            answer = result.get("response", "").strip()

            # Save memory safely
            self.history.append({"role": "User", "content": prompt})
            self.history.append({"role": "Destiny", "content": answer})

            # Hard limit memory growth
            if len(self.history) > 10:
                self.history = self.history[-10:]

            return answer if answer else "Hmm. Say that again?"

        except Exception as e:
            logger.error(f"Ollama error: {e}")
            return "My brain just lagged. Try again."
