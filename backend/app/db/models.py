from sqlalchemy import create_engine, Column, String, DateTime, Integer, Text, Boolean, Float, JSON, ForeignKey, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.sql import func
from datetime import datetime
from app.core.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=settings.DEBUG,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """Get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Models
class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    full_name = Column(String)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    documents = relationship("Document", back_populates="owner")
    analyses = relationship("Analysis", back_populates="owner")

class Document(Base):
    __tablename__ = "documents"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), index=True)
    filename = Column(String, index=True)
    file_type = Column(String)  # pdf, docx, txt, pptx
    file_size = Column(Integer)  # bytes
    file_path = Column(String, unique=True)
    content_hash = Column(String, unique=True, index=True)
    title = Column(String)
    description = Column(Text, nullable=True)
    tags = Column(JSON, default=list)  # List of tags
    metadata = Column(JSON, default=dict)  # Document metadata
    processing_status = Column(String, default="pending")  # pending, processing, completed, failed
    processed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    owner = relationship("User", back_populates="documents")
    chunks = relationship("Chunk", back_populates="document", cascade="all, delete-orphan")
    entities = relationship("Entity", back_populates="document", cascade="all, delete-orphan")
    analyses = relationship("Analysis", back_populates="document", cascade="all, delete-orphan")
    
    __table_args__ = (Index('idx_user_created', 'user_id', 'created_at'),)

class Chunk(Base):
    __tablename__ = "chunks"
    
    id = Column(String, primary_key=True, index=True)
    document_id = Column(String, ForeignKey("documents.id"), index=True)
    chunk_index = Column(Integer)
    content = Column(Text)
    embedding = Column(JSON)  # Vector embedding stored as JSON
    embedding_model = Column(String)  # Model used for embedding
    weaviate_id = Column(String, unique=True, nullable=True)  # Reference to Weaviate
    metadata = Column(JSON, default=dict)  # Chunk metadata (page number, etc.)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    document = relationship("Document", back_populates="chunks")
    
    __table_args__ = (Index('idx_doc_chunk_idx', 'document_id', 'chunk_index'),)

class Entity(Base):
    __tablename__ = "entities"
    
    id = Column(String, primary_key=True, index=True)
    document_id = Column(String, ForeignKey("documents.id"), index=True)
    name = Column(String, index=True)
    entity_type = Column(String)  # PERSON, ORGANIZATION, LOCATION, POLICY, etc.
    description = Column(Text, nullable=True)
    metadata = Column(JSON, default=dict)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    document = relationship("Document", back_populates="entities")
    
    __table_args__ = (Index('idx_doc_entity', 'document_id', 'entity_type'),)

class Analysis(Base):
    __tablename__ = "analyses"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), index=True)
    document_ids = Column(JSON)  # List of document IDs analyzed
    analysis_type = Column(String)  # conflict, summary, recommendation, executive_summary
    status = Column(String, default="pending")  # pending, processing, completed, failed
    result = Column(JSON)  # Analysis result
    metadata = Column(JSON, default=dict)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    owner = relationship("User", back_populates="analyses")
    document = relationship("Document", back_populates="analyses")
    
    __table_args__ = (Index('idx_user_analysis_type', 'user_id', 'analysis_type'),)

class Citation(Base):
    __tablename__ = "citations"
    
    id = Column(String, primary_key=True, index=True)
    chunk_id = Column(String, ForeignKey("chunks.id"), index=True)
    analysis_id = Column(String, ForeignKey("analyses.id"), index=True)
    quote = Column(Text)
    context = Column(Text, nullable=True)
    confidence = Column(Float, default=1.0)  # Confidence score
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    __table_args__ = (Index('idx_analysis_citations', 'analysis_id'),)
