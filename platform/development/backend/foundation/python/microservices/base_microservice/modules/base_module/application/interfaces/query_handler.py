from abc import ABC, abstractmethod
from typing import TypeVar, Generic

TQuery = TypeVar('TQuery')
TResponse = TypeVar('TResponse')


class IQueryHandler(Generic[TQuery, TResponse], ABC):
    """Query handler interface"""
    
    @abstractmethod
    async def handle(self, query: TQuery) -> TResponse:
        """Handle query and return response"""
        pass