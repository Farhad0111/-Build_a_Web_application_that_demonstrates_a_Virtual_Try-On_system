from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

from app.services.tryon.tryon_route import router as tryon_router

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="Virtual Try-On API",
    description="API for virtual clothing try-on using AI",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
os.makedirs("static", exist_ok=True)
os.makedirs("frontend", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Mount templates
templates = Jinja2Templates(directory="frontend")

# Include routers
app.include_router(tryon_router)

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """
    Serve the main HTML interface
    """
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health")
async def health():
    """
    Health check endpoint
    """
    return {"status": "healthy", "message": "Virtual Try-On API is running"}

if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", 8000))
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True
    )
