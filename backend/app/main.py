from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import crawl
from app.core.logger import setup_logging

# Initialize logging
setup_logging()

app = FastAPI(title="Career Crawler API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust as needed for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(crawl.router, prefix="/crawl", tags=["Crawl"])

@app.get("/")
async def root():
    return {"message": "Welcome to Career Crawler API"}
