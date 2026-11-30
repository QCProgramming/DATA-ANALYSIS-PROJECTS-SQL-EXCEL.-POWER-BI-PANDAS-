from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class LessonStep(BaseModel):
    step_id: int
    concept: str
    explanation: str
    code_snippet: Optional[str] = None

class Lesson(BaseModel):
    user_id: str
    lesson_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    topic: str
    steps: List[LessonStep]
    mastery_score: float = 0.0
    is_commercial_access: bool = False