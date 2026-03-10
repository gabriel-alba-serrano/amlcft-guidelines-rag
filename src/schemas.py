from pydantic import BaseModel, Field

class RiskAnswer(BaseModel):
    answer: str = Field(description="Answer to the user's question")
    risk_level: str = Field(description="Risk level: low, medium, high, or unknown")
    evidence: str = Field(description="Excerpt or summary from the document supporting the answer")
    source: str = Field(description="Name of the source document")
    page: int = Field(description="Page number in the source document")