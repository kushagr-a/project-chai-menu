from pydantic import BaseModel

# this is the model for the menu item
class MenuItem(BaseModel):
    id: int
    name: str
    category: str
    description: str
    availability: bool
    price: float


# response standarization model
class MenuResponse(BaseModel):
    status: str = "success"
    count: int
    items: list[MenuItem] # list of menu items