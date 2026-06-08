
from sqlalchemy import Column, Integer, String

from app.database import Base



class Post(Base):

    __tablename__ = "posts"



    id = Column(Integer, primary_key=True, index=True)

    input_url = Column(String)

    resolved_url = Column(String)

    content_type = Column(String)

    title = Column(String)

    summary = Column(String)
