from foundation.python.microservices.base_microservice.modules.base_module.presentation.api.controllers.full_controller_base import FullControllerBase, FullRoute
from pydantic import BaseModel


class CreateModuleRequest(BaseModel):
    microservice: str
    module: str
    runtime: str


class UpdateModuleRequest(BaseModel):
    module: str | None = None
    runtime: str | None = None


class ModuleController(FullControllerBase[CreateModuleRequest, UpdateModuleRequest]):
    prefix = "/builder/modules"
    tags   = ["Builder Modules"]
    routes = {
        FullRoute.INDEX,
        FullRoute.CREATE,
        FullRoute.SEARCH,
        FullRoute.BULK_DESTROY,
    }

    async def index(self):
        return self.success(modules=[])

    async def create(self, body: CreateModuleRequest):
        return self.success(module=body.module)

    async def search(self, q: str):
        return self.success(query=q, results=[])

    async def bulk_destroy(self, body: list):
        return self.success(deleted=body)

