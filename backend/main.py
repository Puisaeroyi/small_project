from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import os
import sys

from routers.form_router import router as form_router
from database import init_db
from config import settings


def get_resource_path(relative_path):
    """Get absolute path to resource, works for dev and PyInstaller"""
    if getattr(sys, 'frozen', False):
        # Running as compiled executable
        base_path = sys._MEIPASS
    else:
        # Running in development
        base_path = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base_path, relative_path)

# Initialize FastAPI app
app = FastAPI(
    title="Shift Handover PDF Generator",
    description="Generate professional PDF shift handover forms",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
init_db()

# Include routers
app.include_router(form_router)

# Mount static files (frontend)
frontend_dir = get_resource_path("frontend")
if os.path.exists(frontend_dir):
    app.mount("/static", StaticFiles(directory=frontend_dir), name="static")


@app.get("/")
async def read_root():
    """Serve the main HTML page"""
    index_path = os.path.join(get_resource_path("frontend"), "index.html")

    if os.path.exists(index_path):
        return FileResponse(index_path)
    else:
        return {
            "message": "Shift Handover PDF Generator API",
            "docs": "/docs",
            "health": "/api/health"
        }


@app.get("/api")
async def api_root():
    """API root endpoint"""
    return {
        "message": "Shift Handover PDF Generator API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/api/health",
            "generate_pdf": "/api/generate-pdf",
            "save_draft": "/api/save-draft",
            "load_draft": "/api/load-draft/{draft_id}",
            "list_drafts": "/api/drafts"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
