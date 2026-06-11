from fastapi import FastAPI

def register_routes(app: FastAPI):
    from modules.generators.python.presentation.api.controllers import router as generators_router
    app.include_router(generators_router)
    # add more modules here