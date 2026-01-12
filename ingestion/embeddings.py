import requests

OLLAMA_URL = "http://localhost:11434"

def embed_texts(texts):
    response = requests.post(
        f"{OLLAMA_URL}/v1/embeddings",
        json={
            "model": "nomic-embed-text",
            "input": texts
        },
        timeout=120
    )
    response.raise_for_status()
    data = response.json()
    return [item["embedding"] for item in data["data"]]
