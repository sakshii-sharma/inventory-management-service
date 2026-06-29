from fastapi import FastAPI

app = FastAPI(
    title="Inventory Management Service",
    description="Production-style Inventory Management Microservice",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Inventory Management Service is running!"
    }