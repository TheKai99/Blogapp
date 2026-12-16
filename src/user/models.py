from sqlalchemy import Column , Integer , String , Boolean , DateTime ,ForeignKey
from sqlalchemy.orm import relationship 
from datetime import datetime
from src.utils.supabase_strorage import get_profile_image_url
from src.utils.db import Base

class PasswordResetToken(Base):
    __tablename__ = "reset_token"

    id = Column(Integer , primary_key=True , index=True)
    user_id = Column(Integer ,ForeignKey('users.id') , nullable=False)
    token = Column(String , unique=True , nullable=False)
    expires_at = Column(DateTime , nullable=False)
    used = Column(Boolean , default=False)

    user = relationship("UserModel" , back_populates="reset_token")


class UserModel(Base):

    __tablename__ = "users"

    id = Column(Integer , primary_key=True ,index=True)
    username = Column(String , unique=True , nullable=False)
    email = Column(String , unique=True , nullable=False)
    password_hash = Column(String ,nullable=False)
    image_file = Column(String , unique=False , nullable=True ,default=None )




# Relationship: lets  user.blogs to get all their blogs
    blogs = relationship("BlogModel" , back_populates="author" , cascade="all , delete-orphan",)

    reset_token = relationship("PasswordResetToken" , back_populates="user" , cascade="all,delete-orphan",)




    @property
    def image_path(self):
        if self.image_file:
            return get_profile_image_url(self.image_file)
        
        return "/static/profile_pics/default.jpg"
