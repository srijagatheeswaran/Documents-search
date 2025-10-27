from fastapi import FastAPI, Query, HTTPException
from sqlalchemy import select
from db_setup import SessionLocal, documents
import numpy as np
from datetime import datetime

app = FastAPI(title="Document Search API")

AUDIT_LOG = "audit.log"


def log_event(event: str):
    with open(AUDIT_LOG, "a") as f:
        f.write(f"{datetime.utcnow().isoformat()} - {event}\n")


def cosine_similarity(vec_a, vec_b):
    a, b = np.array(vec_a), np.array(vec_b)
    if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
        return 0.0
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


@app.get("/documents/search")
def search_documents(query: str = Query(..., min_length=1, max_length=100)):
    session = SessionLocal()
    try:
        log_event(f"SEARCH_QUERY: '{query}'")
        
        query_embedding = np.random.rand(5).tolist()

        docs = session.execute(select(documents)).fetchall()
        if not docs:
            raise HTTPException(status_code=404, detail="No documents found")

        results = []
        for doc in docs:
            similarity = cosine_similarity(query_embedding, doc.embedding_vector)
            results.append({
                "id": doc.id,
                "title": doc.title,
                "abstract": doc.abstract,
                "score": similarity
            })

        results = sorted(results, key=lambda x: x["score"], reverse=True)[:3]
        return {"results": results}

    except Exception as e:
        log_event(f"ERROR: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

    finally:
        session.close()
