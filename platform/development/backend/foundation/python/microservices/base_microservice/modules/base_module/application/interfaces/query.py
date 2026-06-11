from abc import ABC
from typing import TypeVar, Generic

TResponse = TypeVar('TResponse')


class IQuery(Generic[TResponse], ABC):
    """Marker interface for queries (CQRS read operations)"""
    pass