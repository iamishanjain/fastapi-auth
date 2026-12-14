from pydantic import BaseModel, EmailStr
from typing import Optional

class UserModel(BaseModel):
    id: int 
    email: EmailStr
    password: str
    name: Optional[str] = None

class UserUpdateModel(BaseModel):
    email: Optional[EmailStr] = None
    name: Optional[str] = None

class RegisterModel(BaseModel):
    email: EmailStr
    password: str
    name: str

class LoginModel(BaseModel):
    email: EmailStr
    password: str

class UserReturnModel(BaseModel):
    id: int
    email: EmailStr
    name: str

class userWithToken(BaseModel):
    token: str