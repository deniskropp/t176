from sqlalchemy import Column, Integer, Text, Enum as SQLAlchemyEnum
from sqlalchemy.orm import declarative_base
from pydantic import BaseModel
from enum import Enum

# Enum for Prompt Types
class PromptType(str, Enum):
    SYSTEM = "system"
    SESSION = "session"
    TEAM = "team"
    TASK = "task"

# SQLAlchemy Model
Base = declarative_base()

class Prompt(Base):
    __tablename__ = "prompts"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    type = Column(SQLAlchemyEnum(PromptType), nullable=False)

# Pydantic Models
class PromptBase(BaseModel):
    content: str
    type: PromptType

class PromptCreate(PromptBase):
    pass

class PromptUpdate(PromptBase):
    pass

class PromptInDB(PromptBase):
    id: int

    class Config:
        from_attributes = True

class PromptOut(PromptInDB):
    pass
