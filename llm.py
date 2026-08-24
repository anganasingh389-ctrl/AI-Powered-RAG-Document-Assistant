import requests
from time import sleep


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.1:latest"


def generate_answer(question: str, context: str) -> str:

    prompt = f"""
You are a document question-answering assistant.

Answer the user's question ONLY using the information
contained in the provided document context.

If the answer cannot be found in the context, respond exactly:

"The information was not found in the uploaded document."

Do not use outside knowledge.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "keep_alive": "10m",
        "options": {
            "num_predict": 256
        }
    }

    last_error = None
    for attempt in range(2):
        try:
            response = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=180
            )
            response.raise_for_status()
            data = response.json()
            break
        except requests.RequestException as error:
            last_error = error
            if attempt == 0:
                sleep(2)
    else:
        raise RuntimeError(
            f"Ollama could not generate an answer using {MODEL_NAME}: {last_error}"
        ) from last_error

    return data.get("response", "").strip()