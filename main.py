
from fastapi import FastAPI

from app.routes.documents import router as document_router

app = FastAPI(
    title="Document Management API",
    description="A simple CRUD API using FastAPI",
    version="1.0.0"
)

app.include_router(document_router)

@app.get("/")
def root():
    return {
        "message": "Document Management API is running"
    }