from ingestion.loader import load_docs
from ingestion.chunking import chunk_documents
from ingestion.embeddings import embed_texts
from retrieval.vector_store import VectorStore
from generation.prompt import build_prompt
from generation.llm import local_llm   # ✅ VRAI LLM (Ollama)

# -----------------------
# Fonctions métier
# -----------------------

def is_answerable(results, threshold=0.3):
    return max(r["score"] for r in results) > threshold

def confidence_score(results):
    return sum(r["score"] for r in results) / len(results)


# -----------------------
# 1️⃣ INGESTION (au démarrage)
# -----------------------

docs = load_docs()
chunks = chunk_documents(docs)

texts = [c["text"] for c in chunks]
sources = [c["source"] for c in chunks]

embeddings = embed_texts(texts)

store = VectorStore(dim=len(embeddings[0]))
store.add(embeddings, texts, sources)

print("✅ Vector store prêt")


# -----------------------
# 2️⃣ INFÉRENCE (runtime)
# -----------------------

while True:
    question = input("\nQuestion (ou 'exit') : ")
    if question.lower() == "exit":
        break

    # Embedding de la question
    query_emb = embed_texts([question])[0]

    # Retrieval
    results = store.search(query_emb, top_k=3)

    # Anti-hallucination
    if not is_answerable(results):
        print("❌ Je ne sais pas")
        continue

    # Prompt enrichi
    prompt = build_prompt(question, results)

    # ✅ Appel du vrai LLM local (Ollama)
    answer = local_llm(prompt)

    # Score de confiance
    conf = confidence_score(results)

    print("\n🧠 Réponse :")
    print(answer)
    print(f"\n🔎 Confiance : {conf:.2f}")
