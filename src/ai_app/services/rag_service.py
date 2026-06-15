from typing import List, Dict, Any
from sqlalchemy.orm import Session, sessionmaker
import numpy as np
from ai_app.ai.embeddings.base import EmbeddingsProvider
from ai_app.ai.vectorstore.memory import MemoryVectorStore
from ai_app.data import crud

class RAGService:
    def __init__(self, embeddings: EmbeddingsProvider, db_sessionmaker: sessionmaker):
        self.embeddings = embeddings
        self.vs = MemoryVectorStore(dim=embeddings.dim)
        self._db_sessionmaker = db_sessionmaker
        self._id_to_text: dict[int, str] = {}

    def index_from_db(self):
        db = self._db_sessionmaker()
        try:
            docs = crud.get_all_documents(db)
            if docs:
                texts = [d.content for d in docs]
                vecs = self.embeddings.embed_texts(texts)
                meta = [{"doc_id": d.id} for d in docs]
                self.vs.clear()
                self.vs.add_many(vecs, meta)
                self._id_to_text = {d.id: d.content for d in docs}
        finally:
            db.close()

    def ingest(self, texts: List[str]) -> List[int]:
        db = self._db_sessionmaker()
        try:
            ids: list[int] = []
            for t in texts:
                doc = crud.create_document(db, t)
                ids.append(doc.id)
                self._id_to_text[doc.id] = doc.content
            vecs = self.embeddings.embed_texts(texts)
            meta = [{"doc_id": i} for i in ids]
            self.vs.add_many(vecs, meta)
            return ids
        finally:
            db.close()

    def search(self, query: str, k: int = 3) -> List[Dict[str, Any]]:
        q = self.embeddings.embed_texts([query])
        results = self.vs.search(q, k=k)
        out = []
        for score, meta in results:
            doc_id = int(meta["doc_id"])
            out.append({"doc_id": doc_id, "content": self._id_to_text.get(doc_id, ""), "score": score})
        return out
