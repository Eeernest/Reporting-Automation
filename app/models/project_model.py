from datetime import datetime

from sqlalchemy import Column, DECIMAL, ForeignKey, Integer, String, Date, DateTime
from sqlalchemy.orm import Relationship

from app.db.database import Base
from app.models.expense_model import Expense

class Project(Base):
  __tablename__ = "projects"

  id = Column(Integer, primary_key=True, index=True)
  user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
  client_id = Column(Integer, ForeignKey("clients.id"), nullable=False, index=True)
  name = Column(String, nullable=False)
  value = Column(DECIMAL(precision=10, scale=2))
  location = Column(String)
  description = Column(String)
  est_end_date = Column(Date)
  act_end_date = Column(Date)
  created_at = Column(DateTime, default=datetime.utcnow)
  updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


  # Relationships

  client = Relationship("Client", back_populates="client_projects")
  project_expense = Relationship("Expense", back_populates="project", cascade="all, delete-orphan")
  project_item = Relationship("Item", back_populates="project", cascade="all, delete-orphan")
  user = Relationship("User", back_populates="user_project")