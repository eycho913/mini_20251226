from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.models import AnalysisRequest, AnalysisResponse
from app.services.nlp_service import nlp_service

app = FastAPI(
    title="News Analysis API",
    description="An API to analyze news articles, providing summarization and sentiment analysis.",
    version="1.0.0"
)

# Allow all origins for development purposes
origins = [
    "http://localhost",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/api/analyze", response_model=AnalysisResponse)
async def analyze_article(request: AnalysisRequest):
    """
    Analyzes a news article from a given URL.
    - Scrapes the article text.
    - Summarizes the content.
    - Performs sentiment analysis.
    """
    try:
        # The URL from the request is a Pydantic HttpUrl object, convert it to a string
        url_str = str(request.url)
        result = nlp_service.analyze_article(url_str)
        return AnalysisResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
