from pydantic import BaseModel, HttpUrl

class AnalysisRequest(BaseModel):
    url: HttpUrl

class AnalysisResponse(BaseModel):
    title: str
    summary: str
    sentiment: str
    confidence: float
