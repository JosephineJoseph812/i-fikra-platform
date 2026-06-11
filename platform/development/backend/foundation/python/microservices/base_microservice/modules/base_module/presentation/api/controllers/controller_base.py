from fastapi import APIRouter
from typing import Any


class ControllerBase:
    """Base controller for all API controllers"""

    prefix: str = ""
    tags: list[str] = []
    routes: set[str] = set()

    def __init__(self):
        self.router = APIRouter(prefix=self.prefix, tags=self.tags)
        self._register_routes()

    def _register_routes(self):
        """
        Override in child controllers to register all routes.
        Called automatically on instantiation.
        """
        pass

    # ------------------------------------------------------------------ #
    #  Response helpers                                                    #
    # ------------------------------------------------------------------ #

    @staticmethod
    def success(data: dict[str, Any] | None = None, **kwargs) -> dict[str, Any]:
        return {"success": True, **(data or {}), **kwargs}

    @staticmethod
    def error(message: str, code: int = 400, **kwargs) -> dict[str, Any]:
        return {"success": False, "error": message, "code": code, **kwargs}