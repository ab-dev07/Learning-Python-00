from pydantic import BaseModel
from typing import List,Dict,Optional



class Product(BaseModel):
    user_id:str
    items:List[str]
    quantity:Dict[str,int]

class BlogPost(BaseModel):
    title:str
    image_url:Optional[str]=None
    image_url2:str|None=None

cart_one={
      "user_id":"12",
    "items":["laptop","mouse","screen"],
    "quantity":{"laptop":12,"mouse":11,"screen":2},
}

cart=Product(**cart_one)
print(cart)