import logging
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from app.db.database import get_db
from app.services.analysis_service import AnalysisService
from app.core.security import get_current_user

router = APIRouter(prefix="/api/analysis", tags=["analysis"])
logger = logging.getLogger(__name__)

class ConflictDetectionRequest(BaseModel):
    document_ids: List[str]
    focus_areas: List[str] = []

class SummaryRequest(BaseModel):
    document_ids: List[str]
    summary_type: str = "brief"  # brief, detailed, executive
    max_length: int = 500

class RecommendationRequest(BaseModel):
    document_ids: List[str]
    decision_context: str
    criteria: List[str] = []

class ExecutiveSummaryRequest(BaseModel):
    document_ids: List[str]
    focus_areas: List[str] = []

@router.post("/conflicts")
async def detect_conflicts(
    request: ConflictDetectionRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Detect conflicting statements across documents.
    """
    try:
        analysis_service = AnalysisService(db)
        conflicts = await analysis_service.detect_conflicts(
            document_ids=request.document_ids,
            user_id=current_user["user_id"],
            focus_areas=request.focus_areas
        )
        
        return {
            "status": "success",
            "conflicts": conflicts,
            "total_conflicts": len(conflicts)
        }
    except Exception as e:
        logger.error(f"Error detecting conflicts: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/summary")
async def generate_summary(
    request: SummaryRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Generate a summary of documents.
    """
    try:
        analysis_service = AnalysisService(db)
        summary = await analysis_service.generate_summary(
            document_ids=request.document_ids,
            user_id=current_user["user_id"],
            summary_type=request.summary_type,
            max_length=request.max_length
        )
        
        return {
            "status": "success",
            "summary": summary
        }
    except Exception as e:
        logger.error(f"Error generating summary: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/recommendations")
async def get_recommendations(
    request: RecommendationRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Get decision recommendations based on documents.
    """
    try:
        analysis_service = AnalysisService(db)
        recommendations = await analysis_service.get_recommendations(
            document_ids=request.document_ids,
            user_id=current_user["user_id"],
            decision_context=request.decision_context,
            criteria=request.criteria
        )
        
        return {
            "status": "success",
            "recommendations": recommendations
        }
    except Exception as e:
        logger.error(f"Error generating recommendations: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/executive-summary")
async def generate_executive_summary(
    request: ExecutiveSummaryRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Generate an executive summary.
    """
    try:
        analysis_service = AnalysisService(db)
        executive_summary = await analysis_service.generate_executive_summary(
            document_ids=request.document_ids,
            user_id=current_user["user_id"],
            focus_areas=request.focus_areas
        )
        
        return {
            "status": "success",
            "executive_summary": executive_summary
        }
    except Exception as e:
        logger.error(f"Error generating executive summary: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
