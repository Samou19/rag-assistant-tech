from pathlib import Path

def load_docs(path="data/docs"):
    docs = []
    for file in Path(path).rglob("*"):
        if file.suffix in [".md", ".txt"]:
            docs.append({
                "text": file.read_text(encoding="utf-8"),
                "source": file.name
            })
    return docs
