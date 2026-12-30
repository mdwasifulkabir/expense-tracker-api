from pydantic import BaseModel, EmailStr, Field, ConfigDict

class UserCreate(BaseModel):
  email: EmailStr
  username: str = Field(min_length=6, max_length=25)
  password: str = Field(min_length=8, max_length=25)

class UserResponse(BaseModel):
  email: EmailStr
  username: str = Field(min_length=6, max_length=25)

  #Allow pydantic to read object
  model_config = ConfigDict(from_attributes=True)

