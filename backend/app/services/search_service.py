import logging
from typing import List, Dict, Optional
from sqlalchemy.orm import Session
from app.db.models import Document, Chunk, Entity
from app.services.embedding_service import EmbeddingService
from app.services.llm_service import LLMService

logger = logging.getLogger(__name__)

class SearchService:
    def __init__(self, db: Session):
        self.db = db
        self.embedding_service = EmbeddingService()
        self.llm_service = LLMService()

    async def semantic_search(
        self,
        query: str,
        user_id: str,
        top_k: int = 10,
        filters: Dict = None
    ) -> List[Dict]:
        """
        Perform semantic search across documents.
        """
        try:
            # Get query embedding
            query_embedding = await self.embedding_service.embed_text(query)

            # Get all document chunks for user
            chunks = self.db.query(Chunk).join(Document).filter(
                Document.user_id == user_id
            ).all()

            if not chunks:
                return []

            # Calculate similarity scores
            scored_chunks = []
            for chunk in chunks:
                if chunk.embedding:
                    similarity = self.embedding_service.similarity(
                        query_embedding,
                        chunk.embedding
                    )
                    scored_chunks.append({
                        "chunk": chunk,
                        "similarity": similarity
                    })

            # Sort by similarity and get top-k
            scored_chunks.sort(key=lambda x: x["similarity"], reverse=True)
            top_chunks = scored_chunks[:top_k]

            # Format results
            results = []
            for item in top_chunks:
                chunk = item["chunk"]
                results.append({
                    "document_id": chunk.document_id,
                    "document_name": chunk.document.filename,
                    "chunk_id": chunk.id,
                    "chunk_index": chunk.chunk_index,
                    "content": chunk.content[:500],  # Preview
                    "full_content": chunk.content,
                    "similarity_score": round(item["similarity"], 4),
                    "chunk_metadata": chunk.metadata
                })

            return results

        except Exception as e:
            logger.error(f"Error performing semantic search: {str(e)}")
            raise

    async def advanced_search(
        self,
        query: str,
        user_id: str,
        document_ids: List[str] = None,
        entity_types: List[str] = None,
        tags: List[str] = None,
        date_from: str = None,
        date_to: str = None,
        top_k: int = 10
    ) -> List[Dict]:
        """
        Perform advanced search with filters.
        """
        try:
            # Start with semantic search
            results = await self.semantic_search(query, user_id, top_k * 2)

            # Apply document filters
            if document_ids:
                results = [r for r in results if r["document_id"] in document_ids]

            # Apply entity type filters
            if entity_types:
                filtered_results = []
                for result in results:
                    chunk = self.db.query(Chunk).filter(
                        Chunk.id == result["chunk_id"]
                    ).first()
                    if chunk:
                        entities = self.db.query(Entity).filter(
                            Entity.document_id == chunk.document_id,
                            Entity.entity_type.in_(entity_types)
                        ).first()
                        if entities:
                            filtered_results.append(result)
                results = filtered_results

            # Apply tag filters
            if tags:
                results = [r for r in results if any(tag in r.get("tags", []) for tag in tags)]

            return results[:top_k]

        except Exception as e:
            logger.error(f"Error performing advanced search: {str(e)}")
            raise

    def get_document_citations(
        self,
        document_id: str,
        user_id: str
    ) -> List[Dict]:
        """
        Get all citations for a document.
        """
        try:
            document = self.db.query(Document).filter(
                Document.id == document_id,
                Document.user_id == user_id
            ).first()

            if not document:
                return []

            chunks = self.db.query(Chunk).filter(
                Chunk.document_id == document_id
            ).all()

            citations = []
            for chunk in chunks:
                citations.append({
                    "chunk_id": chunk.id,
                    "chunk_index": chunk.chunk_index,
                    "content": chunk.content[:300],
                    "full_content": chunk.content,
                    "metadata": chunk.metadata
                })

            return citations

        except Exception as e:
            logger.error(f"Error getting citations: {str(e)}")
            raise
