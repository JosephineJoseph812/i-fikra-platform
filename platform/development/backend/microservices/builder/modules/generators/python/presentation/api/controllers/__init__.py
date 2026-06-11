from fastapi import APIRouter
from .module_controller import ModuleController

router = APIRouter()

module_controller = ModuleController()
router.include_router(module_controller.router)