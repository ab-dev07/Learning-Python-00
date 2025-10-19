from pydantic import BaseModel


class Product(BaseModel):
    id:int
    name:str
    price:float
    in_stoke:bool=True


product_one=Product(id=12,name="Test",price=45)
print(product_one)