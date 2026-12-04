from fastapi import APIRouter, Depends, HTTPException
from schemas.chat import (
    SessionResponse,
    NewSession,
    NewMessage,
    MessageResponse,
)
from db import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from models.user_session import UserSession
from models.user_message import UserMessage

# --- Роутер ---
router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/session", response_model=SessionResponse)
async def new_session(data: NewSession, db: AsyncSession = Depends(get_session)):
    session = UserSession()
    db.add(session)
    await db.commit()
    await db.refresh(session)
    return session


@router.get("/session", response_model=List[SessionResponse])
async def get_sessions(db: AsyncSession = Depends(get_session)):
    result = await db.execute(select(UserSession).order_by(UserSession.created_at))
    return result.scalars().all()


@router.post("/message", response_model=MessageResponse)
async def create_message(data: NewMessage, db: AsyncSession = Depends(get_session)):
    # проверка существования сессии
    session = await db.get(UserSession, data.session_id)
    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")

    message = UserMessage(session_id=data.session_id, message=data.message)
    db.add(message)
    await db.commit()
    await db.refresh(message)

    # получать историю сообщений и ответов от LLM
    # отправлять историю сообщений в функцию llm из файла llm_client.py и получать ответ на основе истории и запроса пользователя
    # сохранять ответ LLM с ролью assistian в историю сообщений

    return message


@router.get("/message", response_model=List[MessageResponse])
async def get_history(session_id: int, db: AsyncSession = Depends(get_session)):
    result = await db.execute(
        select(UserMessage)
        .where(UserMessage.session_id == session_id)
        .order_by(UserMessage.created_at)
    )
    return result.scalars().all()
