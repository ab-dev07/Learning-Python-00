from pydantic import BaseModel, field_validator,model_validator


class User(BaseModel):
    username:str


    @field_validator("username")
    def username_length(cls,v):
        if len(v)<4:
            raise ValueError("Length should be at least 4")
        return v
class Register(BaseModel):
    password:str
    confirmPassword:str

    @model_validator(mode="after")
    def check_passsword(cls,value):
        if value.password!=value.confirmPassword:
            raise ValueError("Passwords dont match with each other")
        return value
print(User(username="ali usman"))
print(Register(password="12",confirmPassword="12"))