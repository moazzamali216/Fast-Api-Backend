from config.database import supabase
from sqlalchemy import Column, BigInteger, String, ForeignKey
from sqlalchemy.orm import relationship  
from config.database import Base,engine


class File(Base):
    __tablename__ = "Files"  
    
    # Columns
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String, nullable=True)
    customer_id = Column(BigInteger, ForeignKey("Users.id"), nullable=True)
    user = relationship("User", back_populates="files") 


class FileModel:
    @staticmethod
    def fill_table():
        response = supabase.table("Files").select("*").execute()
        return response

    @staticmethod
    def get_file_data(customer_id:int):
            result = supabase.table("Files").select("*").eq("customer_id", customer_id).execute()
            file_names = [file.get('name') for file in result.data]
            return file_names