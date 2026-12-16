from pydantic import BaseModel , Field , EmailStr
from datetime import datetime

class UserSchema(BaseModel):

    username:str = Field(min_length=1 , max_length=120)
    email:EmailStr = Field(max_length=120)
    password:str = Field(min_length=8)



class UserLoginSchema(BaseModel):
    username:str
    password:str


    
class UserResponseSchema(BaseModel):

    id:int
    username:str
    email:EmailStr
    image_file:str | None = None
    image_path:str | None = None


class UserUpdateSchema(BaseModel):

    username:str | None = Field(default=None ,min_length=1 , max_length=120)
    email:EmailStr | None = Field(default=None , max_length=120)
    image_file:str | None = Field(default=None , min_length=1 , max_length=200)

class ChangePassword(BaseModel):
    current_pass:str
    new_pass:str = Field(min_length=8 , max_length=12)
    confirm_new_pass:str = Field(min_length=8 , max_length=12)


class EmailSchema(BaseModel):
    email:EmailStr

class PasswordResetSchema(BaseModel):
    token:str
    new_password:str = Field(min_length=8)


class TokenResetResponseSchema(BaseModel):
    user_id:int
    token:str
    expires_at:datetime
    used:bool




    