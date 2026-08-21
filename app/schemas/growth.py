from pydantic import BaseModel, Field
from typing import List


class GrowthRequest(BaseModel):
    goal: str = Field(..., description="User's growth goal")
    content: str = Field(..., description="Raw content to analyze")


class GrowthResponse(BaseModel):
    title: str = Field(..., description="Title of the growth briefing")
    summary: str = Field(..., description="Brief summary")
    key_insights: List[str] = Field(..., description="List of key insights")
    why_it_matters: str = Field(..., description="Why this information matters for the goal")
    learning_points: List[str] = Field(..., description="List of learning points")
    action: str = Field(..., description="Action the user can take today")
    question: str = Field(..., description="Question for the user to reflect on")