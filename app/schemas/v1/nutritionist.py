from uuid import UUID
from pydantic import BaseModel, EmailStr, Field, ConfigDict

class NutritionistCreate(BaseModel):
    name: str = Field(min_length=2)
    email: EmailStr
    password: str = Field(min_length=8)
    phone: str | None = None
    crn: str | None = None

class NutritionistResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    name: str
    email: EmailStr
    phone: str | None = None
    crn: str | None = None
    
