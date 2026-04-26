from functools import lru_cache
from typing import Annotated, Any
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from transformers import TextClassificationPipeline

from app.services.loader import load_classifier


class TextClassifierService:
    def __init__(self):
        self.classifier_pipeline: TextClassificationPipeline = None

    def load(self):
        self.classifier_pipeline = load_classifier()

    def classify(self, text: str) -> dict[str, float]:
        if self.classifier_pipeline is None:
            raise RuntimeError("Model not loaded. Was lifespan called?")
        print("classifying medical text...")
        return self.classifier_pipeline(text)[0]


@lru_cache()
def get_text_classification_service() -> TextClassifierService:
    return TextClassifierService()


classification_service_dependency = Annotated[TextClassifierService, Depends(get_text_classification_service)]


