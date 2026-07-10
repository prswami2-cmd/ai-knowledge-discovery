import logging
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.services.document_service import DocumentService
from app.core.security import get_current_user

router = APIRouter(prefix="/api/insights", tags=["insights"])
logger = logging.getLogger(__name__)

@router.get("/overview")
async def get_overview(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Get an overview of the document collection.
    """
    try:
        document_service = DocumentService(db)
        overview = document_service.get_collection_overview(
            user_id=current_user["user_id"]
        )
        
        return {
            "status": "success",
            "overview": overview
        }
    except Exception as e:
        logger.error(f"Error getting overview: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/entities")
async def get_entities(
    entity_type: str = None,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Get all extracted entities.
    """
    try:
        document_service = DocumentService(db)
        entities = document_service.get_entities(
            user_id=current_user["user_id"],
            entity_type=entity_type
        )
        
        return {
            "status": "success",
            "entities": entities,
            "total": len(entities)
        }
    except Exception as e:
        logger.error(f"Error getting entities: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/relationships")
async def get_relationships(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Get entity relationships.
    """
    try:
        document_service = DocumentService(db)
        relationships = document_service.get_entity_relationships(
            user_id=current_user["user_id"]
        )
        
        return {
            "status": "success",
            "relationships": relationships,
            "total": len(relationships)
        }
    except Exception as e:
        logger.error(f"Error getting relationships: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
