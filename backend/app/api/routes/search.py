import logging
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from app.db.database import get_db
from app.services.search_service import SearchService
from app.core.security import get_current_user

router = APIRouter(prefix="/api/search", tags=["search"])
logger = logging.getLogger(__name__)

class SearchQuery(BaseModel):
    query: str
    top_k: int = 10
    filters: dict = {}

class AdvancedSearchQuery(BaseModel):
    query: str
    document_ids: List[str] = []
    entity_types: List[str] = []
    tags: List[str] = []
    date_from: str = None
    date_to: str = None
    top_k: int = 10

@router.post("")
async def semantic_search(
    search_query: SearchQuery,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Perform semantic search across all user's documents.
    """
    try:
        search_service = SearchService(db)
        results = await search_service.semantic_search(
            query=search_query.query,
            user_id=current_user["user_id"],
            top_k=search_query.top_k,
            filters=search_query.filters
        )
        
        return {
            "status": "success",
            "query": search_query.query,
            "results": results,
            "total": len(results)
        }
    except Exception as e:
        logger.error(f"Error performing search: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/advanced")
async def advanced_search(
    search_query: AdvancedSearchQuery,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Perform advanced search with multiple filters.
    """
    try:
        search_service = SearchService(db)
        results = await search_service.advanced_search(
            query=search_query.query,
            user_id=current_user["user_id"],
            document_ids=search_query.document_ids,
            entity_types=search_query.entity_types,
            tags=search_query.tags,
            date_from=search_query.date_from,
            date_to=search_query.date_to,
            top_k=search_query.top_k
        )
        
        return {
            "status": "success",
            "query": search_query.query,
            "results": results,
            "total": len(results)
        }
    except Exception as e:
        logger.error(f"Error performing advanced search: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/citations/{document_id}")
async def get_citations(
    document_id: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Get all citations/references for a specific document.
    """
    try:
        search_service = SearchService(db)
        citations = search_service.get_document_citations(
            document_id=document_id,
            user_id=current_user["user_id"]
        )
        
        return {
            "status": "success",
            "document_id": document_id,
            "citations": citations,
            "total": len(citations)
        }
    except Exception as e:
        logger.error(f"Error retrieving citations: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
