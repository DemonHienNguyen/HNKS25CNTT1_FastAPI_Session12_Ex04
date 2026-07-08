from pydantic import BaseModel, Field, ConfigDict
from typing import Generic, TypeVar, Any

T = TypeVar("T")

class RespondAPI(BaseModel, Generic["T"]):
    status_code: int
    message: str
    data: T | None = Field(default=None)
    error: str | dict[str, Any] | None = Field(default=None)
    timestamp: str 
    path: str 


class StudentOutput(BaseModel):
    id: int
    name: str 
    
    model_config = ConfigDict(
        from_attributes= True 
    )