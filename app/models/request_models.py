from pydantic import BaseModel, ConfigDict


class ClassificationRequestText(BaseModel):
    text: str
    model_config = ConfigDict(json_schema_extra={
        "example": {
            "text": "בדיקת דם: Hb 10.8 (נמוך), WBC 13.2K ↑. המטופל אומר 'לא מרגיש משהו מיוחד'. מומלץ בדיקה חוזרת בעוד שבוע."
        }
    })

