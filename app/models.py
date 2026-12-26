from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.database import Base

class ResearchPaperList(Base):
    __tablename__ = "paperlist"
    
    id = Column(Integer, primary_key= True, index=True)
    title = Column(String, nullable= False)
    rating = Column(Float, nullable= False)
    created_at = Column(DateTime, server_default=func.now(), nullable= False)
    updated_at = Column(DateTime,server_default=func.now(), onupdate=func.now(), nullable= False)