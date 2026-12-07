from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, Response, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.security import create_access_token, create_refresh_token, decode_token, hash_password, verify_password
from app.db.session import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, TokenResponse, UserMe

router = APIRouter(prefix='/auth', tags=['auth'])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/api/auth/login')


async def get_current_user(db: AsyncSession = Depends(get_db), token: str = Depends(oauth2_scheme)) -> User:
    try:
        payload = decode_token(token, settings.jwt_secret)
        user_id = payload.get('sub')
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid token')

    user = await db.get(User, int(user_id))
    if not user or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found')
    return user


@router.post('/login', response_model=TokenResponse)
async def login(data: LoginRequest, response: Response, db: AsyncSession = Depends(get_db)):
    user = (await db.execute(select(User).where(User.email == data.email.lower()))).scalar_one_or_none()
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid credentials')

    access_token = create_access_token(str(user.id))
    refresh_token = create_refresh_token(str(user.id))
    response.set_cookie(
        key='refresh_token',
        value=refresh_token,
        httponly=True,
        samesite='lax',
        secure=False,
        max_age=timedelta(days=settings.refresh_token_expire_days).total_seconds(),
    )
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


@router.get('/me', response_model=UserMe)
async def get_me(current_user: User = Depends(get_current_user)):
    return UserMe(id=current_user.id, email=current_user.email, is_admin=current_user.is_admin, full_name=current_user.full_name)


@router.post('/refresh', response_model=TokenResponse)
async def refresh_token(refresh_token: str | None = None, db: AsyncSession = Depends(get_db), response: Response = None):
    token_value = refresh_token or (response and response.headers.get('cookie'))
    if not token_value:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Missing refresh token')
    try:
        payload = decode_token(token_value, settings.jwt_refresh_secret)
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid refresh token')

    user = await db.get(User, int(payload.get('sub')))
    if not user or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid user')

    new_access = create_access_token(str(user.id))
    new_refresh = create_refresh_token(str(user.id))
    return TokenResponse(access_token=new_access, refresh_token=new_refresh)


@router.post('/logout')
async def logout(response: Response):
    response.delete_cookie('refresh_token')
    return {'detail': 'Logged out'}
