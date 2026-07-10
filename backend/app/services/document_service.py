import logging
import os
import uuid
from typing import List, Dict, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from app.db.models import Document, Chunk, Entity
from app.utils.document_processor import DocumentProcessor
from app.services.embedding_service import EmbeddingService
from app.core.config import settings

logger = logging.getLogger(__name__)

class DocumentService:
    def __init__(self, db: Session):
        self.db = db
        self.processor = DocumentProcessor()
        self.embedding_service = EmbeddingService()

    async def upload_document(self, file, user_id: str) -> Dict:
        """
        Upload and process a document.
        """
        try:
            # Validate file
            if not self._validate_file(file.filename):
                raise ValueError(f"File type not allowed: {file.filename}")

            # Read file content
            content = await file.read()
            file_size = len(content)

            if file_size > settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024:
                raise ValueError(f"File size exceeds {settings.MAX_UPLOAD_SIZE_MB}MB")

            # Save file
            doc_id = str(uuid.uuid4())
            file_path = os.path.join("uploads", user_id, doc_id, file.filename)
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            with open(file_path, "wb") as f:
                f.write(content)

            # Create document record
            document = Document(
                id=doc_id,
                user_id=user_id,
                filename=file.filename,
                file_type=file.filename.split(".")[-1].lower(),
                file_size=file_size,
                file_path=file_path,
                content_hash=self._hash_content(content),
                title=file.filename,
                processing_status="processing"
            )
            
            self.db.add(document)
            self.db.commit()
            self.db.refresh(document)

            # Process document (extract text, create chunks, embeddings)
            await self._process_document(document)

            document.processing_status = "completed"
            document.processed_at = datetime.utcnow()
            self.db.commit()

            logger.info(f"Successfully uploaded and processed document: {doc_id}")

            return {
                "id": document.id,
                "filename": document.filename,
                "file_type": document.file_type,
                "file_size": document.file_size,
                "status": document.processing_status,
                "created_at": document.created_at.isoformat()
            }

        except Exception as e:
            logger.error(f"Error uploading document: {str(e)}")
            raise

    async def _process_document(self, document: Document):
        """
        Process document: extract text, create chunks, and generate embeddings.
        """
        try:
            # Extract text from document
            text = self.processor.extract_text(document.file_path, document.file_type)
            
            if not text or len(text.strip()) == 0:
                raise ValueError("No text extracted from document")

            # Extract entities
            entities = self.processor.extract_entities(text)
            for entity in entities:
                db_entity = Entity(
                    id=str(uuid.uuid4()),
                    document_id=document.id,
                    name=entity["name"],
                    entity_type=entity["type"],
                    description=entity.get("description", "")
                )
                self.db.add(db_entity)

            # Create chunks
            chunks = self.processor.chunk_text(
                text,
                chunk_size=settings.CHUNK_SIZE,
                chunk_overlap=settings.CHUNK_OVERLAP
            )

            # Generate embeddings and store chunks
            for idx, chunk_text in enumerate(chunks):
                # Get embedding
                embedding = await self.embedding_service.embed_text(chunk_text)

                # Create chunk record
                chunk = Chunk(
                    id=str(uuid.uuid4()),
                    document_id=document.id,
                    chunk_index=idx,
                    content=chunk_text,
                    embedding=embedding,
                    embedding_model=settings.OPENAI_EMBEDDING_MODEL,
                    metadata={"chunk_index": idx, "text_length": len(chunk_text)}
                )
                self.db.add(chunk)
            
            self.db.commit()
            logger.info(f"Processed {len(chunks)} chunks for document {document.id}")

        except Exception as e:
            logger.error(f"Error processing document {document.id}: {str(e)}")
            raise

    def list_documents(self, user_id: str, skip: int = 0, limit: int = 50) -> List[Dict]:
        """
        List documents for a user.
        """
        documents = self.db.query(Document).filter(
            Document.user_id == user_id
        ).offset(skip).limit(limit).all()

        return [
            {
                "id": doc.id,
                "filename": doc.filename,
                "file_type": doc.file_type,
                "file_size": doc.file_size,
                "title": doc.title,
                "description": doc.description,
                "tags": doc.tags,
                "processing_status": doc.processing_status,
                "processed_at": doc.processed_at.isoformat() if doc.processed_at else None,
                "created_at": doc.created_at.isoformat(),
                "chunks_count": len(doc.chunks)
            }
            for doc in documents
        ]

    def get_document(self, document_id: str, user_id: str) -> Optional[Dict]:
        """
        Get document details.
        """
        document = self.db.query(Document).filter(
            Document.id == document_id,
            Document.user_id == user_id
        ).first()

        if not document:
            return None

        return {
            "id": document.id,
            "filename": document.filename,
            "file_type": document.file_type,
            "file_size": document.file_size,
            "title": document.title,
            "description": document.description,
            "tags": document.tags,
            "processing_status": document.processing_status,
            "processed_at": document.processed_at.isoformat() if document.processed_at else None,
            "created_at": document.created_at.isoformat(),
            "updated_at": document.updated_at.isoformat(),
            "chunks_count": len(document.chunks),
            "entities_count": len(document.entities)
        }

    def delete_document(self, document_id: str, user_id: str) -> bool:
        """
        Delete a document.
        """
        document = self.db.query(Document).filter(
            Document.id == document_id,
            Document.user_id == user_id
        ).first()

        if not document:
            return False

        # Delete file
        if os.path.exists(document.file_path):
            os.remove(document.file_path)

        # Delete from database (cascades to chunks and entities)
        self.db.delete(document)
        self.db.commit()

        logger.info(f"Deleted document {document_id}")
        return True

    def get_collection_overview(self, user_id: str) -> Dict:
        """
        Get overview statistics of user's document collection.
        """
        documents = self.db.query(Document).filter(
            Document.user_id == user_id
        ).all()

        total_documents = len(documents)
        total_size = sum(doc.file_size for doc in documents)
        total_chunks = sum(len(doc.chunks) for doc in documents)
        
        file_types = {}
        for doc in documents:
            file_types[doc.file_type] = file_types.get(doc.file_type, 0) + 1

        return {
            "total_documents": total_documents,
            "total_size_mb": round(total_size / (1024 * 1024), 2),
            "total_chunks": total_chunks,
            "file_types": file_types,
            "processing_status": {
                "completed": sum(1 for doc in documents if doc.processing_status == "completed"),
                "processing": sum(1 for doc in documents if doc.processing_status == "processing"),
                "failed": sum(1 for doc in documents if doc.processing_status == "failed")
            }
        }

    def get_entities(self, user_id: str, entity_type: Optional[str] = None) -> List[Dict]:
        """
        Get entities from user's documents.
        """
        query = self.db.query(Entity).join(Document).filter(
            Document.user_id == user_id
        )

        if entity_type:
            query = query.filter(Entity.entity_type == entity_type)

        entities = query.all()

        return [
            {
                "id": entity.id,
                "name": entity.name,
                "entity_type": entity.entity_type,
                "description": entity.description,
                "document_id": entity.document_id
            }
            for entity in entities
        ]

    def get_entity_relationships(self, user_id: str) -> List[Dict]:
        """
        Get entity relationships (co-occurrences in documents).
        """
        # Simple implementation: entities that appear in same document
        documents = self.db.query(Document).filter(
            Document.user_id == user_id
        ).all()

        relationships = []
        for doc in documents:
            entities = doc.entities
            for i, entity1 in enumerate(entities):
                for entity2 in entities[i+1:]:
                    relationships.append({
                        "entity1": entity1.name,
                        "entity1_type": entity1.entity_type,
                        "entity2": entity2.name,
                        "entity2_type": entity2.entity_type,
                        "relationship_type": "co-occurrence",
                        "document_id": doc.id,
                        "document_name": doc.filename
                    })

        return relationships

    def _validate_file(self, filename: str) -> bool:
        """
        Validate file extension.
        """
        ext = filename.split(".")[-1].lower()
        return ext in settings.ALLOWED_FILE_TYPES

    def _hash_content(self, content: bytes) -> str:
        """
        Generate hash of content.
        """
        import hashlib
        return hashlib.sha256(content).hexdigest()
