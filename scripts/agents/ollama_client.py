import os
import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.getenv("OPENAI_MODEL", "llama3.2")

class OllamaLLM:
    def __init__(self, model=None, temperature=0.2, timeout=300):
        self.model = model or OLLAMA_MODEL
        self.temperature = temperature
        self.timeout = timeout

    def invoke(self, prompt):
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": self.temperature},
        }
        r = requests.post(OLLAMA_URL, json=payload, timeout=self.timeout)
        r.raise_for_status()
        data = r.json()
        class R:
            content = data.get("response", "")
        return R()