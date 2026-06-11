from enum import StrEnum
from typing import Any, Generic, TypeVar
from pydantic import BaseModel
from .crud_controller_base import CrudControllerBase, CrudRoute

CreateSchema = TypeVar("CreateSchema", bound=BaseModel)
UpdateSchema = TypeVar("UpdateSchema", bound=BaseModel)

class FullRoute(StrEnum):
    # CRUD (inherited)
    INDEX    = CrudRoute.INDEX
    CREATE   = CrudRoute.CREATE
    SHOW     = CrudRoute.SHOW
    UPDATE   = CrudRoute.UPDATE
    DESTROY  = CrudRoute.DESTROY
    # Extended
    SEARCH        = "search"
    BULK_CREATE   = "bulk_create"
    BULK_UPDATE   = "bulk_update"
    BULK_DESTROY  = "bulk_destroy"
    RESTORE       = "restore"
    EXPORT        = "export"
    COUNT         = "count"


class FullControllerBase(CrudControllerBase[CreateSchema, UpdateSchema], Generic[CreateSchema, UpdateSchema]):
    """
    Extends CrudControllerBase with search, bulk ops, restore, export, count.

    Example:
        routes = {FullRoute.INDEX, FullRoute.SEARCH, FullRoute.BULK_DESTROY}
    """

    # ------------------------------------------------------------------ #
    #  Extended handlers                                                   #
    # ------------------------------------------------------------------ #

    async def search(self, q: str) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement search()")

    async def bulk_create(self, body: list) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement bulk_create()")

    async def bulk_update(self, body: list) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement bulk_update()")

    async def bulk_destroy(self, body: list) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement bulk_destroy()")

    async def restore(self, id: int) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement restore()")

    async def export(self) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement export()")

    async def count(self) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} must implement count()")

FullControllerBase._route_map = {
    **CrudControllerBase._route_map,
    FullRoute.SEARCH:       ("get",  "/search",       lambda self: self.search),
    FullRoute.BULK_CREATE:  ("post", "/bulk",          lambda self: self.bulk_create),
    FullRoute.BULK_UPDATE:  ("put",  "/bulk",          lambda self: self.bulk_update),
    FullRoute.BULK_DESTROY: ("delete", "/bulk",        lambda self: self.bulk_destroy),
    FullRoute.RESTORE:      ("post", "/{id}/restore",  lambda self: self.restore),
    FullRoute.EXPORT:       ("get",  "/export",        lambda self: self.export),
    FullRoute.COUNT:        ("get",  "/count",         lambda self: self.count),
}