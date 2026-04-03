from functools import lru_cache
from typing import Annotated, Any

from fastapi import Depends
from transformers import TextClassificationPipeline

from app.services.loader import load_classifier


class TextClassifierService:
    def __init__(self):
        self.classifier_pipeline: TextClassificationPipeline = load_classifier()

    def classify(self, text:str) -> dict[str, float]:
        print("classifying medical text...")
        return self.classifier_pipeline(text)[0]


@lru_cache()
def get_text_classification_service():
    return TextClassifierService()


classification_service_dependency = Annotated[TextClassifierService, Depends(get_text_classification_service)]