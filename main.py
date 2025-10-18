from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import posts

app = FastAPI(
    title="InstaClone API",
    description="A simple Instagram-style post API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(posts.router, prefix="/posts", tags=["posts"])

@app.get("/")
def read_root():
    return {"message": "Welcome to InstaClone API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}