from fastapi import FastAPI

from development.backend.microservices.builder.modules.generators.python.presentation.api.controllers.modules_controller import router as module_router
from presentation.api.controllers.service_controller import router as service_router

app = FastAPI(
    title="Builder Generators Module",
    description="Platform, Domain, Service and Module Generators",
    version="1.11.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

app.include_router(
    module_router,
    prefix="/api/generators/modules",
    tags=["Modules"]
)

app.include_router(
    service_router,
    prefix="/api/generators/services",
    tags=["Services"]
)


@app.get(
    "/",
    tags=["Home"]
)
async def home():
    return {
        "module": "Generators",
        "runtime": "Python",
        "swagger": "/docs",
        "openapi": "/openapi.json"
    }