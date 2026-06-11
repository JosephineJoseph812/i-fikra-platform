from enum import StrEnum
from typing import Any, Generic, TypeVar
from pydantic import BaseModel
from .controller_base import ControllerBase

CreateSchema = TypeVar("CreateSchema", bound=BaseModel)
UpdateSchema = TypeVar("UpdateSchema", bound=BaseModel)


class CrudRoute(StrEnum):
    INDEX   = "index"
    CREATE  = "create"
    SHOW    = "show"
    UPDATE  = "update"
    DESTROY = "destroy"


class CrudControllerBase(ControllerBase, Generic[CreateSchema, UpdateSchema]):
    """
    CRUD base. Declare which routes to activate via the `routes` class attribute.

    Example:
        routes = {CrudRoute.INDEX, CrudRoute.CREATE}
    """

    _route_map: dict  # defined after methods

    def _register_routes(self):
        for route in self.routes:
            entry = self._route_map.get(route)
            if entry:
                method, path, handler = entry
                getattr(self.router, method)(path, summary=route.title())(handler)

    # ------------------------------------------------------------------ #
    #  Handlers                                                            #
    # ------------------------------------------------------------------ #

    async def index(self) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement index()")

    async def create(self, body: CreateSchema) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement create()")

    async def show(self, id: int) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement show()")

    async def update(self, id: int, body: UpdateSchema) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement update()")

    async def destroy(self, id: int) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement destroy()")


CrudControllerBase._route_map = {
    CrudRoute.INDEX:   ("get",    "/",     lambda self: self.index),
    CrudRoute.CREATE:  ("post",   "/",     lambda self: self.create),
    CrudRoute.SHOW:    ("get",    "/{id}", lambda self: self.show),
    CrudRoute.UPDATE:  ("put",    "/{id}", lambda self: self.update),
    CrudRoute.DESTROY: ("delete", "/{id}", lambda self: self.destroy),
}