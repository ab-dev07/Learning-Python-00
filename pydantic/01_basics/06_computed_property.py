from pydantic import BaseModel,computed_field,Field


class Product(BaseModel):
    price:int
    quantity:int
    @computed_field
    @property
    def total(self)->float:
        return self.price*self.quantity
print(Product(price=10,quantity=5).total)


class Booking(BaseModel):
    user_id:int
    room_id:int
    nights:int=Field(...,ge=1)
    rate_per_night:int
    @computed_field
    @property
    def total_amount(self)->float:
        return self.nights*self.rate_per_night

booking=Booking(
    user_id=12,
    room_id=23,
    nights=3,
    rate_per_night=100
)
print(booking)
print(booking.model_dump())