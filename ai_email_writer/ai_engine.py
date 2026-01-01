import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:1b"


def generate_email(instruction: str, tone: str) -> str:
    system_prompt = (
        "You are a professional email writing assistant.\n"
        f"Tone: {tone}\n"
        "Write ONE complete email.\n"
        "Include a Subject line at the top.\n"
        "Do NOT ask questions.\n"
        "Do NOT provide multiple versions."
    )

    payload = {
        "model": MODEL_NAME,
        "prompt": f"{system_prompt}\n\nUser request:\n{instruction}",
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    return response.json()["response"].strip()
