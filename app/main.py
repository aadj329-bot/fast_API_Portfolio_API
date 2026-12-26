import logging
from logging import basicConfig
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.error_handlers import duplicate_resource_handler, resource_not_found_handler
from app.exceptions import DuplicateResourceError, ResourceNotFoundError
from app.routes import authenti, profile, project, skill, status, task


app = FastAPI()


# Configure logging
logging.basicConfig(level=logging.INFO)
logging.getLogger("uvicorn").handlers.clear()
logging.getLogger("uvicorn.error").setLevel(logging.INFO)
logging.getLogger("uvicorn.access").setLevel(logging.INFO)


# Configure CORS
origins = [
    "https://localhost",
    "https://localhost:8080",
    "https://127.0.0.1:8080"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Include routers
app.include_router(authenti.router)
app.include_router(profile.router)
logging.info("Profile router included in FastAPI app")
app.include_router(project.router)
app.include_router(skill.router)
app.include_router(status.router)
app.include_router(task.router)


# Exception handlers
app.add_exception_handler(ResourceNotFoundError, resource_not_found_handler)
app.add_exception_handler(DuplicateResourceError, duplicate_resource_handler)


# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to Aaron's GitHub API"}


# Health endpoint
@app.get("/health")
async def health():
    return {"status": "ok"}