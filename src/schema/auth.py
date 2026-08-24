from pydantic import BaseModel, Field


class RegisterUser(BaseModel):
    username : str = Field(...)
    password : str = Field(...)
    
class LoginUser(BaseModel):
    username : str = Field(...)
    password : str = Field(...)