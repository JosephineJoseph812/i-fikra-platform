from abc import ABC, abstractmethod
from typing import TypeVar, Generic

TCommand = TypeVar('TCommand')
TResponse = TypeVar('TResponse')


class ICommandHandler(Generic[TCommand], ABC):
    """Command handler interface"""
    
    @abstractmethod
    async def handle(self, command: TCommand) -> None:
        """Handle command"""
        pass


class ICommandHandlerWithResponse(Generic[TCommand, TResponse], ABC):
    """Command handler with response"""
    
    @abstractmethod
    async def handle(self, command: TCommand) -> TResponse:
        """Handle command and return response"""
        pass