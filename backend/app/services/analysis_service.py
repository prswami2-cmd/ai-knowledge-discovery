import logging
from typing import List, Dict
from sqlalchemy.orm import Session
from app.db.models import Document, Chunk, Analysis
from app.services.embedding_service import EmbeddingService
from app.services.llm_service import LLMService
import uuid
from datetime import datetime

logger = logging.getLogger(__name__)

class AnalysisService:
    def __init__(self, db: Session):
        self.db = db
        self.embedding_service = EmbeddingService()
        self.llm_service = LLMService()

    async def detect_conflicts(
        self,
        document_ids: List[str],
        user_id: str,
        focus_areas: List[str] = None
    ) -> List[Dict]:
        """
        Detect conflicting statements across documents.
        """
        try:
            # Get all chunks from specified documents
            chunks = self.db.query(Chunk).join(Document).filter(
                Chunk.document_id.in_(document_ids),
                Document.user_id == user_id
            ).all()

            if len(chunks) < 2:
                return []

            # Prepare text for LLM
            documents_text = {}
            for doc_id in document_ids:
                doc = self.db.query(Document).filter(Document.id == doc_id).first()
                if doc:
                    text = " ".join([chunk.content for chunk in doc.chunks])
                    documents_text[doc_id] = text[:5000]  # Limit to first 5000 chars

            # Use LLM to detect conflicts
            conflicts = await self.llm_service.detect_conflicts(
                documents_text=documents_text,
                focus_areas=focus_areas
            )

            # Store analysis result
            analysis = Analysis(
                id=str(uuid.uuid4()),
                user_id=user_id,
                document_ids=document_ids,
                analysis_type="conflict",
                status="completed",
                result=conflicts
            )
            self.db.add(analysis)
            self.db.commit()

            return conflicts

        except Exception as e:
            logger.error(f"Error detecting conflicts: {str(e)}")
            raise

    async def generate_summary(
        self,
        document_ids: List[str],
        user_id: str,
        summary_type: str = "brief",
        max_length: int = 500
    ) -> Dict:
        """
        Generate a summary of documents.
        """
        try:
            # Get all text from documents
            documents_text = {}
            for doc_id in document_ids:
                doc = self.db.query(Document).filter(Document.id == doc_id).first()
                if doc:
                    text = " ".join([chunk.content for chunk in doc.chunks])
                    documents_text[doc_id] = text[:10000]  # Limit text

            # Generate summary using LLM
            summary = await self.llm_service.generate_summary(
                documents_text=documents_text,
                summary_type=summary_type,
                max_length=max_length
            )

            # Store analysis result
            analysis = Analysis(
                id=str(uuid.uuid4()),
                user_id=user_id,
                document_ids=document_ids,
                analysis_type="summary",
                status="completed",
                result={"summary": summary}
            )
            self.db.add(analysis)
            self.db.commit()

            return {"summary": summary, "summary_type": summary_type}

        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            raise

    async def get_recommendations(
        self,
        document_ids: List[str],
        user_id: str,
        decision_context: str,
        criteria: List[str] = None
    ) -> Dict:
        """
        Get decision recommendations based on documents.
        """
        try:
            # Get all text from documents
            documents_text = {}
            for doc_id in document_ids:
                doc = self.db.query(Document).filter(Document.id == doc_id).first()
                if doc:
                    text = " ".join([chunk.content for chunk in doc.chunks])
                    documents_text[doc_id] = text[:10000]

            # Generate recommendations using LLM
            recommendations = await self.llm_service.generate_recommendations(
                documents_text=documents_text,
                decision_context=decision_context,
                criteria=criteria
            )

            # Store analysis result
            analysis = Analysis(
                id=str(uuid.uuid4()),
                user_id=user_id,
                document_ids=document_ids,
                analysis_type="recommendation",
                status="completed",
                result=recommendations
            )
            self.db.add(analysis)
            self.db.commit()

            return recommendations

        except Exception as e:
            logger.error(f"Error generating recommendations: {str(e)}")
            raise

    async def generate_executive_summary(
        self,
        document_ids: List[str],
        user_id: str,
        focus_areas: List[str] = None
    ) -> Dict:
        """
        Generate an executive summary.
        """
        try:
            # Get all text from documents
            documents_text = {}
            for doc_id in document_ids:
                doc = self.db.query(Document).filter(Document.id == doc_id).first()
                if doc:
                    text = " ".join([chunk.content for chunk in doc.chunks])
                    documents_text[doc_id] = text[:15000]

            # Generate executive summary
            exec_summary = await self.llm_service.generate_executive_summary(
                documents_text=documents_text,
                focus_areas=focus_areas
            )

            # Store analysis result
            analysis = Analysis(
                id=str(uuid.uuid4()),
                user_id=user_id,
                document_ids=document_ids,
                analysis_type="executive_summary",
                status="completed",
                result=exec_summary
            )
            self.db.add(analysis)
            self.db.commit()

            return exec_summary

        except Exception as e:
            logger.error(f"Error generating executive summary: {str(e)}")
            raise
