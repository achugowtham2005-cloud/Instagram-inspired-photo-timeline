from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Photo(Base):

    __tablename__ = "photos"

    id = Column(Integer,primary_key=True,index=True)

    image_url = Column(String(255))

    year = Column(Integer)

    month = Column(Integer)
    
class Profile(Base):

    __tablename__ = "profile"

    id = Column(Integer, primary_key=True)

    username = Column(String(100))

    profile_image = Column(String(255))
    
class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    username = Column(
        String(100),
        unique=True,
        nullable=False
    )

    password = Column(
        String(255),
        nullable=False
    )