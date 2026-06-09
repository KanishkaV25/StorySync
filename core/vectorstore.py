import chromadb
from sentence_transformers import SentenceTransformer

# =========================
# EMBEDDING MODEL
# =========================

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# =========================
# CHROMADB CLIENT
# =========================

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="story_memory"
)

# =========================
# STORE FACTS
# =========================

import uuid

def store_facts(facts):

    # Clear old data for fresh rebuild

    existing = collection.get()

    if existing["ids"]:

        collection.delete(
            ids=existing["ids"]
        )

        print(
            f"Deleted {len(existing['ids'])} old facts."
        )

    documents = []
    embeddings = []
    ids = []

    for fact in facts:

        if not fact.strip():
            continue

        documents.append(fact)

        embeddings.append(
            model.encode(fact).tolist()
        )

        ids.append(
            str(uuid.uuid4())
        )

    collection.add(
        documents=documents,
        embeddings=embeddings,
        ids=ids
    )

    print(
        f"Stored {len(documents)} facts in ChromaDB."
    )
# =========================
# SEARCH MEMORY
# =========================

def search_memory(
    query,
    top_k=3
):

    query_embedding = model.encode(
        query
    ).tolist()

    results = collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=top_k
    )

    return results["documents"][0]