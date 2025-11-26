from typing_extensions import Annotated
from fastapi import Depends, FastAPI, Request
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.middleware.cors import CORSMiddleware
from db import create_all_tables
from .routers import projects
import time

app = FastAPI(lifespan=create_all_tables)

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://soymaximo.dev",
        "http://localhost:3000",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Permite todos los headers
)

app.include_router(projects.router, prefix="/api")

@app.middleware("http")
async def log_request_time(request: Request, call_next):
  start_time = time.time()
  response = await call_next(request)
  process_time = time.time() - start_time
  print(f"Request processed in {process_time:.4f} seconds")

  return response

# security = HTTPBasic()

# @app.get("/")
# async def root(credentials: Annotated[HTTPBasicCredentials, Depends(security)]):
#     print(credentials)
#     return {"message": "Welcome to the Project Management API"}
