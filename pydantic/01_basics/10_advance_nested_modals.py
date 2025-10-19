from pydantic import BaseModel
from typing import Optional , List , Union

# Optional Nested Model 
class Address(BaseModel):
    street:str
    city:str
    postal_code:int

class Company(BaseModel):
    name:str
    address:Optional[Address]=None

class Employee(BaseModel):
    name:str
    company:Optional[Company]=None

print(Employee(name="Ali"))
employee={
    "name":"Ali",
    "company":{
        "name":"Estrosoft",
        "address":{
            "street":"12",
            "city":"Lahore",
            "postal_code":12
        }
    }
}
print(Employee(**employee))

# Mixed Data Types

class TextContent(BaseModel):
    type:str="Text"
    content:str
class ImageContent(BaseModel):
    type:str="Image"
    url:str
    alt_text:str
class Article(BaseModel):
    title:str
    section:List[Union[TextContent,ImageContent]]

article={
    "title":"First Article",
    "section":[
        TextContent(
            content="First text content"
        ),
        ImageContent(
            url="abc@gmail.com",
            alt_text="none"
        )
    ]
}
print(Article(**article))


# Deeply Nested Structure

class Country(BaseModel):
    name:str
    code:str
class State(BaseModel):
    name:str
    country:Country
class City(BaseModel):
    name:str
    state:State
class Address(BaseModel):
    street:str
    city:City
    postal_code:int
class Organization(BaseModel):
    name:str
    branches:Optional[List["Address"]]=None
Organization.model_rebuild()

print(
    Organization(
        name="Estrosoft",
        branches=[
            Address(
                street="12",
                postal_code=5400,
                city=City(
                    name="Lahore",
                    state=State(
                        name="Punjab",
                        country=Country(
                            name="Pakistan",
                            code="+92"
                        )
                    )

                )
            )
        ]
    )
)
