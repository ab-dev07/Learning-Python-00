from pydantic import BaseModel , ConfigDict
from datetime import datetime
from typing import Optional, List



class Address(BaseModel):
    street:str
    city:str
    zip_code:str

class User(BaseModel):
    name:str
    email:str
    address:Address
    tags:List[str]
    createdAt:datetime

    model_config=ConfigDict(
        json_encoders={datetime:lambda v: v.strftime("%d-%m-%Y %H:%M:%S")}
    )

user=User(
    name="Ali",
    email="abc@gmail.com",
    address=Address(
        street="abc",
        city="Lahore",
        zip_code="12"
    ),
    tags=["a","b"],
    createdAt=datetime(2025,10,20,20,30)
)
print(user)

print("="*30)
python_dict=user.model_dump()
print(python_dict)
print("="*30)
json=user.model_dump_json()
print(json)
print("="*30)