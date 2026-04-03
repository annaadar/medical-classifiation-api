from fastapi import HTTPException
from fastapi import APIRouter
from app.models.request_models import ClassificationRequestText
from app.models.response_models import ClassificationResponse
from app.services.classifier import classification_service_dependency

router = APIRouter()


@router.post("/classify", response_model=ClassificationResponse)
async def classify(payload: ClassificationRequestText, classifier_service:classification_service_dependency):
    try:
        result = classifier_service.classify(payload.text)
        print(result)
        return ClassificationResponse(category=result["label"], confidence=round(result["score"], 4))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

