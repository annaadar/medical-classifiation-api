from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.api.routes import router
from app.services.classifier import get_text_classification_service
from app.services.loader import load_classifier

TITLE = "Medical files text Classification API"
DESCRIPTION = "An AI-powered API for medical text classification"
VERSION = "1.0.0"





@asynccontextmanager
async def lifespan(app: FastAPI):
    get_text_classification_service().load()  # warms the lru_cache and loads the model
    yield

app = FastAPI(title=TITLE, description=DESCRIPTION, version=VERSION, lifespan=lifespan)
app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "Medical Files Text Classification API",
        "docs": "/docs"
    }

