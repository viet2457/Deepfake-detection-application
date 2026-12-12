from pydantic import BaseModel
from typing import Optional

class DetectionResponse(BaseModel):
    label: str
    confidence: float
    runtime_ms: float
    message: Optional[str] = None
    processed_frames: Optional[int] = None

class HealthResponse(BaseModel):
    status: str
