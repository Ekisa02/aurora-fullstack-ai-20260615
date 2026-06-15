from sqlalchemy.orm import Session
from ai_app.data.models import Document

def create_document(db: Session, content: str) -> Document:
    doc = Document(content=content)
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc

def get_all_documents(db: Session) -> list[Document]:
    return list(db.query(Document).order_by(Document.id.asc()).all())
