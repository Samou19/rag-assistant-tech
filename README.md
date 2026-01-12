# 🧠 Tech RAG Assistant – Local GenAI Project

Un **assistant RAG (Retrieval-Augmented Generation)** entièrement **local**, construit en Python, permettant d’interroger une base de documents techniques via un **LLM local (Ollama)**.

> 🎯 Objectif : démontrer une **architecture GenAI propre**, robuste, et **adaptée aux contraintes entreprise** (offline / sans cloud).

---

## 🚀 Fonctionnalités

- 📄 Ingestion de documents Markdown
- ✂️ Chunking intelligent des textes
- 🔢 Embeddings sémantiques **réels** (Ollama)
- 🔎 Recherche vectorielle avec FAISS
- 🧠 Génération de réponses via **LLM local (Mistral)**
- 🚫 Anti-hallucination (“Je ne sais pas” si l’info n’existe pas)
- 📊 Score de confiance basé sur la similarité
- 🧱 Architecture modulaire et maintenable

---

## 🏗️ Architecture du projet

rag-assistant-tech/
│
├── ingestion/
│ ├── loader.py # Chargement des documents
│ ├── chunking.py # Découpage en chunks
│ └── embeddings.py # Embeddings via Ollama
│
├── retrieval/
│ └── vector_store.py # FAISS / recherche vectorielle
│
├── generation/
│ ├── prompt.py # Construction du prompt RAG
│ └── llm.py # LLM local (Ollama)
│
├── data/
│ └── docs/ # Documents métier (.md)
│
├── app.py # Orchestration end-to-end
├── requirements.txt
└── README.md


---

## 🧠 Principe RAG (en bref)

1. Les documents sont chargés et découpés en **chunks**
2. Chaque chunk est transformé en **embedding vectoriel**
3. Les embeddings sont stockés dans un **vector store (FAISS)**
4. Une question utilisateur est elle aussi vectorisée
5. Les chunks les plus proches sont récupérés (**retrieval**)
6. Le LLM génère une réponse **uniquement à partir de ce contexte**

---

## ⚙️ Prérequis

- Python **≥ 3.10**
- Environnement virtuel recommandé
- **Ollama installé en local**

👉 Installer Ollama : https://ollama.com

---

## 📦 Installation

### 1️⃣ Créer et activer un environnement virtuel

```bash
python -m venv genai-env
genai-env\Scripts\activate   # Windows
```

### 2️⃣ Installer les dépendances Python
```bash
pip install -r requirements.txt
```
### 3️⃣ Installer les modèles Ollama

```bash
ollama pull mistral
ollama pull nomic-embed-text
```

### ▶️ Lancer l’application

```bash
python app.py
```

### 🧪 Exemples de questions

```bash
✅ Vector store prêt
Question (ou 'exit') : Comment fonctionne le pipeline de feature engineering ?
```

### 🔒 Pourquoi un LLM local ?

- Aucun appel cloud

- Fonctionne hors réseau

- Adapté aux environnements entreprise contraints

- Données 100 % locales

- Architecture facilement migrable vers Azure / OpenAI

### 🧪 Limitations connues

- Latence plus élevée au premier appel (chargement du modèle)

- Performances dépendantes du CPU / RAM

- Pas encore d’API REST (CLI uniquement)

### 🔜 Améliorations possibles

 - Affichage des sources utilisées dans la réponse

 - API FastAPI (/chat)

 - Cache des embeddings

 - Évaluation automatique RAG (recall, faithfulness)

 - Interface web simple


### 💬 Ce que ce projet démontre

- Compréhension profonde du RAG

- Maîtrise des contraintes infra réelles

- Architecture GenAI propre et modulaire

- Capacité à travailler sans dépendance cloud

- Niveau Data Scientist / ML Engineer senior


### 🧑‍💻 Auteur

Projet réalisé dans un objectif de montée en compétence **GenAI / LLM / RAG**.