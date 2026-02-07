"""Main module for our AI API."""

from fastapi import FastAPI

from routers import health
from routers import inference
from routers import crud

app = FastAPI(title="Dog/Cat Classification API", version="0.1")

app.include_router(health.router)
app.include_router(inference.router)
app.include_router(crud.router)
