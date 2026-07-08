from sqlalchemy.orm import Mapped, mapped_column 
from sqlalchemy import Integer, String
from database import Base 

class StudentModel(Base):
    __tablename__ = "Student"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    
