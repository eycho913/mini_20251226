import torch
from newspaper import Article, ArticleException
from transformers import pipeline, PreTrainedTokenizerFast, BartForConditionalGeneration

class NLPService:
    def __init__(self):
        # Initialize models only once
        self.summarizer_model_name = "gogamza/kobart-summarization"
        self.sentiment_model_name = "matthewburke/korean_sentiment"
        
        # Load summarization model
        self.summarizer = pipeline("summarization", model=self.summarizer_model_name)

        # Load sentiment analysis model
        self.sentiment_analyzer = pipeline(
            "sentiment-analysis", 
            model=self.sentiment_model_name
        )

    def analyze_article(self, url: str):
        try:
            article = self._scrape_article(url)
            summary = self._summarize_text(article.text)
            sentiment = self._analyze_sentiment(article.text)
            
            return {
                "title": article.title,
                "summary": summary,
                "sentiment": sentiment['label'],
                "confidence": sentiment['score']
            }
        except (ArticleException, ValueError) as e:
            # Handle cases where the article can't be downloaded, parsed, or is empty
            print(f"Error processing article at {url}: {e}")
            raise ValueError(f"Failed to process article. It might be an invalid URL or protected content.")
        except Exception as e:
            # Handle other unexpected errors, including model errors
            print(f"An unexpected error occurred: {e}")
            raise RuntimeError("An internal error occurred during analysis.")

    def _scrape_article(self, url: str) -> Article:
        """Downloads and parses an article from a URL."""
        article = Article(url, language='ko')
        article.download()
        article.parse()
        
        if not article.text:
            raise ValueError("Could not extract text from the article.")
            
        return article

    def _summarize_text(self, text: str) -> str:
        """Summarizes the given text."""
        # Ensure text is not too long for the model
        # A simple truncation is used here. More sophisticated methods could be used.
        max_length = 2048
        truncated_text = text[:max_length]
        
        summary_result = self.summarizer(truncated_text, max_length=150, min_length=40, do_sample=False)
        return summary_result[0]['summary_text']

    def _analyze_sentiment(self, text: str) -> dict:
        """Analyzes the sentiment of the given text."""
        # Truncate text to fit model's max input size
        max_length = 512
        truncated_text = text[:max_length]
        
        sentiment_result = self.sentiment_analyzer(truncated_text)
        return sentiment_result[0]

# Create a single instance to be used by the API
nlp_service = NLPService()
