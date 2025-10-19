from pydantic import BaseModel



class Address(BaseModel):
    street:str
    city:str
    postal_code:int

class User(BaseModel):
    id:int
    name:str
    address:Address

address=Address(
    street="12",
    city="lahore",
    postal_code=5400
)
user=User(
    id=12,
    name="Ali",
    address=address
)
print(user)

user_data={
    "id":12,
    "name":"Ali",
    "address":{
       "street":"12",
       "city":"lahore",
       "postal_code":12
    }
}
print(User(**user_data))