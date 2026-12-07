from pydantic import BaseModel, EmailStr

from app.schemas.common import OrmModel


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(OrmModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'


class UserMe(OrmModel):
    id: int
    email: str
    is_admin: bool = True
    full_name: str | None = None
