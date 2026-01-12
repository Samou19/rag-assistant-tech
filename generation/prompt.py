def build_prompt(question, contexts):
    context_text = "\n\n".join(
        [f"[{c['source']}]\n{c['text']}" for c in contexts]
    )

    return f"""
        Tu es un assistant technique interne.

        RÈGLES STRICTES :
        - Utilise uniquement le CONTEXTE ci-dessous.
        - Si la réponse n'est pas dans le contexte, répond : "Je ne sais pas".
        - Cite les sources utilisées.

        CONTEXTE :
        {context_text}

        QUESTION :
        {question}

        RÉPONSE :
        """
