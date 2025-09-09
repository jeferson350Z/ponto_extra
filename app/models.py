from pydantic import BaseModel, Field, EmailStr, ConfigDict
from typing import Optional

class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=80)
    email: EmailStr
    age: int = Field(..., ge=0)
    is_active: bool = True

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=80)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = None

class UserInDB(UserBase):
    id: str = Field(..., alias="_id")
    model_config = ConfigDict(populate_by_name=True, from_attributes=True)

class UserOut(UserBase):
    id: str