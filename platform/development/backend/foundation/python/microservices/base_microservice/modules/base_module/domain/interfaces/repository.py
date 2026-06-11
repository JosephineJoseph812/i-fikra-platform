from abc import ABC, abstractmethod
from typing import TypeVar, Generic, List, Optional, Callable
from uuid import UUID

T = TypeVar('T')


class IRepository(Generic[T], ABC):
    """Generic repository interface"""
    
    @abstractmethod
    async def get_by_id(self, id: UUID) -> Optional[T]:
        """Get entity by ID"""
        pass
    
    @abstractmethod
    async def get_all(self) -> List[T]:
        """Get all entities"""
        pass
    
    @abstractmethod
    async def find(self, predicate: Callable[[T], bool]) -> List[T]:
        """Find entities matching predicate"""
        pass
    
    @abstractmethod
    async def add(self, entity: T) -> None:
        """Add new entity"""
        pass
    
    @abstractmethod
    async def update(self, entity: T) -> None:
        """Update existing entity"""
        pass
    
    @abstractmethod
    async def delete(self, entity: T) -> None:
        """Delete entity"""
        pass
    
    @abstractmethod
    async def save_changes(self) -> int:
        """Save all changes"""
        pass
    
    @abstractmethod
    async def exists(self, id: UUID) -> bool:
        """Check if entity exists"""
        pass