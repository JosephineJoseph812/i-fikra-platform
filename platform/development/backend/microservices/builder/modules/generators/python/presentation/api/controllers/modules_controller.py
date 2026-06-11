from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class GenerateModuleRequest(BaseModel):
    microservice: str
    module: str
    runtime: str


@router.post(
    "/generate-module",
    summary="Generate Module"
)
async def generate_module(
    request: GenerateModuleRequest
):
    """
    Generates a module structure inside a microservice.
    """

    # TODO:
    # call Application layer

    return {
        "success": True,
        "generator": "module",
        "microservice": request.microservice,
        "module": request.module,
        "runtime": request.runtime
    }


@router.post(
    "/regenerate-module",
    summary="Regenerate Module"
)
async def regenerate_module(
    request: GenerateModuleRequest
):
    """
    Regenerates an existing module.
    """

    return {
        "success": True,
        "action": "regenerate",
        "module": request.module
    }


@router.delete(
    "/{module_name}",
    summary="Delete Module"
)
async def delete_module(
    module_name: str
):
    """
    Deletes generated module.
    """

    return {
        "success": True,
        "deleted": module_name
    }


@router.get(
    "/templates",
    summary="Get Module Templates"
)
async def get_templates():
    return {
        "templates": [
            "crud",
            "event-driven",
            "workflow",
            "integration",
            "metadata"
        ]
    }