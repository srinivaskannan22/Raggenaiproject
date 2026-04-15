from fastapi import FastAPI
from app.api.dbhelper.database import engine
from app.api.dbhelper import models
from app.api import routes
from fastapi.middleware.cors import CORSMiddleware
import os

origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
]

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
models.Base.metadata.create_all(engine)


app.include_router(routes.router)
