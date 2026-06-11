from fastapi import APIRouter
from pydantic import BaseModel



router = APIRouter()


class GenerateRequest(BaseModel):
    runtime: str
    microservice_name: str

@router.get("/generators")
async def generation():
    return {"status": "ok"}

@router.post("/generators/generate_module")
async def generate(request: GenerateRequest):
    return {"status": "generated"}
    use_case = GenerateUseCase()
    await use_case.execute(
        runtime=request.runtime,
        microservice_name=request.microservice_name
    )

    return {"status": "generated"}
