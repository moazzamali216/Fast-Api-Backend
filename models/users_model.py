from config.database import supabase
from sqlalchemy import Column, Integer, String, Numeric
from sqlalchemy.orm import relationship  
from config.database import Base    



class User(Base):
    __tablename__ = "Users"  
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=True)
    country = Column(String, nullable=True)
    gender = Column(String, nullable=True)
    CNIC = Column(Numeric, nullable=True) 
    email = Column(String, nullable=True)
    files = relationship("File", back_populates="user")


    
