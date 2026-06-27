from datetime import datetime
from uuid import uuid4
from sqlalchemy import Column, String, DateTime, UUID
from app.database import Base

class Nutritionist(Base):
    __tablename__ = 'nutritionists'
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    password_hash = Column(String(255), nullable=False)
    phone = Column(String(255), nullable=True)
    crn = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)