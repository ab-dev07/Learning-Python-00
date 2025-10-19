from pydantic import BaseModel,Field
from typing import Optional
import re


class Employee(BaseModel):
   id:str
   name:str= Field(
      ...,
      min_length=3,
      max_length=50,
      description="Enter Name:",
      examples="Abd Usman",
   )
   department:Optional[str]="General"
   salary:float=Field(
      ...,
      ge=1000,
      lt=10000000
   )
class User(BaseModel):
#    email:str=Field(...,regex=r"")
#    number:int=Field(...,regex=r"")
   discount:int=Field(
      default=5
   )

print(User())