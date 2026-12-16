from typing import Literal
from pydantic import BaseModel, Field

class TicketAnalysis(BaseModel):
    # ticket_id: str = Field(..., description="Unique identifier for the ticket")
    sentiment: str = Field(..., description="Sentiment analysis result of the ticket")
    priority: Literal["Low", "Medium", "High"] = Field(..., description="Priority level of the ticket")
    category: str = Field(..., description="Category of the ticket based on content analysis")
    summary: str = Field(..., description="Brief summary of the ticket content")
    suggested_response: str = Field(..., description="Suggested professional response to the ticket")
    requires_human_review: bool = Field(..., description="Indicates if the ticket requires human review based on content analysis")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Model-reported confidence in the category and priority assessment; not a calibrated probability")

