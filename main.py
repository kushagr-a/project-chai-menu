from fastapi import FastAPI

app = FastAPI(
    title="Chai point menu API",
    description="Read only menu Api for kisok display and mobile app",
    version="1.0.0"
)

@app.get("/")
async def read_root():
    return {
        "message": "Hello, World!",
        "status": "Healthy"
        }