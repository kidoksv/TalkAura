import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from backend.config.database import get_db
from backend.models.user import LoginProvider
from backend.schemas.auth import LoginRequest, OAuthRequest, RegisterRequest, TokenPair
from backend.schemas.user import UserOut
from backend.services.auth_service import AuthError, authenticate_user, issue_tokens, oauth_login, register_user

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut)
async def register(payload: RegisterRequest, db: AsyncSession = Depends(get_db)):
    try:
        return await register_user(db, payload.email, payload.password, payload.nickname)
    except AuthError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/login", response_model=TokenPair)
async def login(payload: LoginRequest, db: AsyncSession = Depends(get_db)):
    try:
        user = await authenticate_user(db, payload.email, payload.password)
        return await issue_tokens(db, user)
    except AuthError as exc:
        raise HTTPException(status_code=401, detail=str(exc))


@router.post("/google", response_model=TokenPair)
async def google_login(payload: OAuthRequest, db: AsyncSession = Depends(get_db)):
    email, _, subject = payload.id_token.partition(":")
    user = await oauth_login(db, email, LoginProvider.google, subject or str(uuid.uuid4()))
    return await issue_tokens(db, user)


@router.post("/apple", response_model=TokenPair)
async def apple_login(payload: OAuthRequest, db: AsyncSession = Depends(get_db)):
    email, _, subject = payload.id_token.partition(":")
    user = await oauth_login(db, email, LoginProvider.apple, subject or str(uuid.uuid4()))
    return await issue_tokens(db, user)
