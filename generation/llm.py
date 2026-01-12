import requests
import json

OLLAMA_URL = "http://localhost:11434"

def local_llm(prompt):
    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": True,          # ✅ STREAMING
            "options": {
                "temperature": 0.2,
                "num_predict": 300   # ✅ limite la longueur de sortie
            }
        },
        stream=True,
        timeout=300                # ✅ timeout plus large
    )

    response.raise_for_status()

    output = []
    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            if "response" in data:
                output.append(data["response"])
            if data.get("done"):
                break

    return "".join(output)



def dummy_llm(prompt):
    return "Réponse simulée basée sur le contexte."
