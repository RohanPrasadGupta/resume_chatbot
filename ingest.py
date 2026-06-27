import os
import sys
from dotenv import load_dotenv
from pinecone import Pinecone

# Import all three knowledge bases
sys.path.append(os.path.dirname(__file__))
from knowledge_base.cv_data import CHUNKS as CV_CHUNKS
from knowledge_base.aiandrag_data import CHUNKS as AIANDRAG_CHUNKS
from knowledge_base.virtualsoc_data import CHUNKS as VIRTUALSOC_CHUNKS

load_dotenv()

# ── Connect to Pinecone ───────────────────────────────────────────
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index(host=os.getenv("PINECONE_HOST"))

def flatten_metadata(metadata: dict) -> dict:
    """
    Pinecone only accepts strings, numbers, and booleans as metadata values.
    Lists and nested dicts must be flattened.
    """
    flat = {}
    for key, value in metadata.items():
        if isinstance(value, list):
            flat[key] = ", ".join(str(v) for v in value)
        elif isinstance(value, dict):
            flat[key] = str(value)
        else:
            flat[key] = value
    return flat

def build_records(chunks: list[dict]) -> list[dict]:
    """
    Convert our chunk format into Pinecone record format.
    Pinecone inference indexes use _id + text + flat metadata fields.
    """
    records = []
    for chunk in chunks:
        flat_meta = flatten_metadata(chunk["metadata"])
        record = {
            "_id": chunk["id"],
            "text": chunk["text"],
            **flat_meta
        }
        records.append(record)
    return records

def ingest_in_batches(records: list[dict], batch_size: int = 50):
    """
    Pinecone recommends batches of 50-100 records.
    """
    total = len(records)
    for i in range(0, total, batch_size):
        batch = records[i:i + batch_size]
        index.upsert_records(namespace="resume", records=batch)
        print(f"  Uploaded {min(i + batch_size, total)}/{total} records")

def main():
    all_chunks = CV_CHUNKS + AIANDRAG_CHUNKS + VIRTUALSOC_CHUNKS
    print(f"Total chunks to ingest: {len(all_chunks)}")
    print(f"  CV chunks:        {len(CV_CHUNKS)}")
    print(f"  AiAndRAG chunks:  {len(AIANDRAG_CHUNKS)}")
    print(f"  VirtualSOC chunks:{len(VIRTUALSOC_CHUNKS)}")

    records = build_records(all_chunks)

    print("\nIngesting to Pinecone...")
    ingest_in_batches(records)

    # Verify
    stats = index.describe_index_stats()
    print(f"\n✅ Done. Total vectors in index: {stats['total_vector_count']}")

if __name__ == "__main__":
    main()