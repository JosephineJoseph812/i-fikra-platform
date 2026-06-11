from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class GenerateServiceRequest(BaseModel):
    platform: str
    domain: str
    service: str
    runtime: str


@router.post(
    "/generate",
    summary="Generate Microservice"
)
async def generate_service(
    request: GenerateServiceRequest
):
    """
    Generates a microservice.
    """

    # TODO:
    # call Application layer

    return {
        "success": True,
        "generator": "service",
        "platform": request.platform,
        "domain": request.domain,
        "service": request.service,
        "runtime": request.runtime
    }


@router.post(
    "/regenerate",
    summary="Regenerate Microservice"
)
async def regenerate_service(
    request: GenerateServiceRequest
):
    return {
        "success": True,
        "action": "regenerate",
        "service": request.service
    }


@router.delete(
    "/{service_name}",
    summary="Delete Microservice"
)
async def delete_service(
    service_name: str
):
    return {
        "success": True,
        "deleted": service_name
    }


@router.get(
    "/templates",
    summary="Get Service Templates"
)
async def get_templates():
    return {
        "templates": [
            "standard",
            "gateway",
            "integration",
            "metadata",
            "identity"
        ]
    }