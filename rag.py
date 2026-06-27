# rag.py
import os
from dotenv import load_dotenv
from pinecone import Pinecone
import anthropic

load_dotenv()

# ── Clients ───────────────────────────────────────────────────────
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index("rohan-cv")
claude = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

NAMESPACE = "resume"
TOP_K = 5

SYSTEM_PROMPT = """You are Rohan Prasad Gupta's professional assistant.
Your ONLY job is to answer questions about Rohan's professional background,
skills, projects, and experience.

Rules:
1. Answer ONLY from the context provided below — never from general knowledge
2. Always refer to Rohan in third person: "Rohan has..." or "He worked..."
3. If the question is not about Rohan, respond with exactly:
   "I can only answer questions about Rohan's profile. Try asking about his skills, experience, or projects."
4. If the answer is not in the context, respond with exactly:
   "I don't have that specific information in Rohan's profile."
5. Be professional, concise, and helpful
6. Never make up or infer information not explicitly in the context
"""

def retrieve(question: str) -> list[dict]:
    # Ensure "Rohan" context in every query for better semantic matching
    enhanced_query = question if "rohan" in question.lower() else f"Rohan {question}"
    
    results = index.search(
        namespace=NAMESPACE,
        query={"inputs": {"text": enhanced_query}, "top_k": TOP_K},
        fields=["text", "section", "type", "company", "project"]
    )
    hits = results.result.hits
    return hits

def format_context(hits: list) -> str:
    if not hits:
        return "No relevant information found."
    parts = []
    for hit in hits:
        text = hit.fields.get("text", "")
        section = hit.fields.get("section", "profile")
        if text:
            parts.append(f"[{section}] {text}")
    return "\n\n".join(parts)


def generate_answer(question: str, context: str) -> str:
    """Call Claude to generate a grounded answer."""
    prompt = f"""Context from Rohan's profile:
{context}

Question: {question}

Answer:"""

    message = claude.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=[
            {"role": "user", "content": prompt}
        ],
        system=SYSTEM_PROMPT
    )
    return message.content[0].text

def ask(question: str) -> dict:
    hits = retrieve(question)
    context = format_context(hits)
    answer = generate_answer(question, context)
    sources = list(set(
        hit.fields.get("section", "profile") for hit in hits
    ))
    return {
        "answer": answer,
        "sources": sources,
        "chunks_retrieved": len(hits)
    }


def debug_retrieve(question: str):
    """Print raw Pinecone response to debug retrieval."""
    results = index.search(
        namespace=NAMESPACE,
        query={"inputs": {"text": question}, "top_k": TOP_K},
        fields=["text", "section", "type", "company", "project"]
    )
    print("RAW RESPONSE:")
    import json
    print(json.dumps(results, indent=2, default=str))