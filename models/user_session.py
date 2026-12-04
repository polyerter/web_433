from db import Base
from sqlalchemy import Column, Integer, DateTime
from sqlalchemy.orm import relationship

from datetime import datetime

# --- Модели БД ---
class UserSession(Base):
    __tablename__ = "user_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    created_at = Column(DateTime, default=datetime.now, nullable=False)

    messages = relationship(
        "UserMessage",
        back_populates="session",
        cascade="all, delete-orphan",
    )
