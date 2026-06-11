from abc import ABC
from typing import TypeVar, Generic

TResponse = TypeVar('TResponse')


class ICommand(ABC):
    """Marker interface for commands (CQRS write operations)"""
    pass


class ICommandWithResponse(Generic[TResponse], ABC):
    """Command with return value"""
    pass