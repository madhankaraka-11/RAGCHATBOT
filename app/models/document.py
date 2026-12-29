
from sqlalchemy import  Column,Integer,DateTime,String 
from sqlalchemy.sql import func
from app.core.database import Base

class Document(Base):
    __tablename__="documents"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    description=Column(String(500))
    file_path = Column(String(500), nullable=True)


    create_at=Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


