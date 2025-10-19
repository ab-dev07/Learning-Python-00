from pydantic import BaseModel , field_validator , model_validator
from datetime import datetime

class User(BaseModel):
    first_name:str
    last_name:str
    @field_validator("first_name","last_name")
    def check_capitalize(cls,v):
        if not v.istitle():
            print("values are not capitize"+v)
        return v
    
print(User(first_name="A",last_name="b"))


class Register(BaseModel):
    email:str
    @field_validator("email")
    def normalize_email(cls,v):
        v2 = v.lower().strip()
        print(v2)
        return v
    
print(Register(email="abcWr@gmail.c oc     m"))

class Product(BaseModel):
    price:str #$4.44

    @field_validator("price",mode="before")
    def parse_price(cls,v):
        if isinstance(v,str):
            return float(v.replace("$","").replace(",",""))
        return v
    
class DateRange(BaseModel):
    start_date:datetime
    end_date:datetime

    @model_validator(mode="after")
    def valide_date_range(cls,v):
        if v.start_date>=v.end_date:
            raise ValueError("Range is not valid")
        return v