from fastapi import FastAPI, Query, HTTPException
from models import MenuItem, MenuResponse
from data import menu_items

app = FastAPI(
    title="Chai point menu API",
    description="Read only menu Api for kisok display and mobile app",
    version="1.0.0",
)


@app.get("/")
async def read_root():
    return {"message": "Hello, World!", "status": "Healthy"}


# /menu --> this is a path operation that returns the menu items
# /menu?category=beverage&availability=true --> this is a query parameter that filters the menu items by category and availability


@app.get("/menu", response_model=MenuResponse)
def get_menu(category: str | None = Query(None, description="Filter by category")):
    if category:
        filtered = [item for item in menu_items if item["category"].lower() == category.lower()]
        if not filtered:
            raise HTTPException(
                status_code=404,
                detail=f"No items found for the given category: {category}",
            )
        return MenuResponse(count=len(filtered), items=filtered)

    # this returns all the menu items if no category is provided
    return MenuResponse(count=len(menu_items), items=menu_items)


# /menu/{item_id} --> this is a path parameter that returns a specific menu item by its id
@app.get("/menu/{item_id}", response_model=MenuItem)
def get_menu_item(item_id: int):
    for item in menu_items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail=f"Item not found: {item_id}")
