import logging

from fastapi import APIRouter, HTTPException

from app.schemas.growth import GrowthRequest, GrowthResponse
from app.services.deepseek import DeepSeekService

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/health")
async def health_check():
    return {"status": "ok"}


@router.post("/api/v1/growth/generate", response_model=GrowthResponse)
async def generate_growth_content(request: GrowthRequest):
    """Generate growth content based on user goal and raw content."""
    try:
        deepseek_service = DeepSeekService()
        response = deepseek_service.generate_growth_content(request.goal, request.content)
        return response
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Internal server error: {e}")
        raise HTTPException(
            status_code=500, 
            detail="AI service temporarily unavailable"
        )