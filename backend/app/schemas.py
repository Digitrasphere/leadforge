from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Any, List, Dict

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class LeadOut(BaseModel):
    id: int
    name: Optional[str] = None
    industry: Optional[str] = None
    website: Optional[str] = None
    location: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    score: float = 0.0
    meta: Dict[str, Any] = {}

    class Config:
        from_attributes = True

class LeadSeedIn(BaseModel):
    items: List[Dict[str, Any]] = Field(default_factory=list)
