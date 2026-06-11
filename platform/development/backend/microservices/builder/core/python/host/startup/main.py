import sys
import os
from pathlib import Path
from fastapi.responses import RedirectResponse
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .route_registry import register_routes


# Climbs: startup/ → host/ → python/ → core/ → builder/ → microservices/ → backend/
backend_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "..", "..")
)
if backend_root not in sys.path:
    sys.path.insert(0, backend_root)

# Add the app directory to Python path
app_dir = Path(__file__).parent.parent.parent.parent.parent
sys.path.insert(0, str(app_dir))

# Create FastAPI app
app = FastAPI(
    title="Builder Service",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.description =   "Organization: " + os.getenv("ORGANIZATION_CODE", "unknown") + \
                "\n\nPlatform: " + os.getenv("PLATFORM_CODE", "unknown") + \
                "\n\nEnvironment: " + os.getenv("ENVIRONMENT", "unknown") + \
                "\n\nRuntime: python"


# Root endpoint
@app.get("/")
@app.get("/builder")
async def builder():

    import os
    if os.getenv("ENVIRONMENT", "unknown") == "dev":
        return RedirectResponse(
            url="/docs",
            status_code=302
        )
    else:
        return {
            "service": "i-fikra Builder2 Service",
            "version": "1.14.0",
            "organization": os.getenv("ORGANIZATION_CODE", "unknown"),
            "platform": os.getenv("PLATFORM_CODE", "unknown"),
            "environment": os.getenv("ENVIRONMENT", "unknown")
        }


register_routes(app)