from typing import TypeVar, Generic, List, Optional, Callable
from uuid import UUID
from abc import ABC
from domain.interfaces.repository import IRepository

T = TypeVar('T')


class RepositoryBase(Generic[T], IRepository[T], ABC):
    """Generic repository base implementation"""
    
    def __init__(self, db_context):
        self._context = db_context
    
    async def get_by_id(self, id: UUID) -> Optional[T]:
        """Get entity by ID"""
        # Implementation depends on ORM (SQLAlchemy, etc.)
        raise NotImplementedError
    
    async def get_all(self) -> List[T]:
        """Get all entities"""
        raise NotImplementedError
    
    async def find(self, predicate: Callable[[T], bool]) -> List[T]:
        """Find entities matching predicate"""
        raise NotImplementedError
    
    async def add(self, entity: T) -> None:
        """Add new entity"""
        raise NotImplementedError
    
    async def update(self, entity: T) -> None:
        """Update existing entity"""
        raise NotImplementedError
    
    async def delete(self, entity: T) -> None:
        """Delete entity"""
        raise NotImplementedError
    
    async def save_changes(self) -> int:
        """Save all changes"""
        return await self._context.commit()
    
    async def exists(self, id: UUID) -> bool:
        """Check if entity exists"""
        entity = await self.get_by_id(id)
        return entity is not None