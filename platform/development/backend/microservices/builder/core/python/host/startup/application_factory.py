from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from implementation.backend.microservices.builder.core.host.startup.python.route_registry import register_routes
from implementation.backend.microservices.builder.core.host.startup.python.dependency_injection import configure_dependencies
from implementation.backend.microservices.builder.core.host.startup.python.swagger import configure_swagger


def create_application() -> FastAPI:
    app = FastAPI(
        title="Platform Builder Service",
        version="1.18.0",
        docs_url="/docs",
        redoc_url=None,
    )

    @app.get("/", include_in_schema=False)
    async def root():
        return RedirectResponse(url="/docs")

    ''' @app.get("/", tags=["System"])
    async def root():
        return {
            "service": "builder",
            "status": "running",
            "version": "1.17.0"
        } '''

    @app.get("/health", tags=["System"])
    async def health():
        return {"status": "healthy"}

    configure_swagger(app)
    configure_dependencies(app)
    register_routes(app)

    return app