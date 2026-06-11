from typing import TypeVar, Generic, Any
from abc import ABC
from uuid import UUID

TId = TypeVar('TId')

class EntityBase(Generic[TId], ABC):
    """
    Base class for all entities with strongly-typed identifier
    """
    
    def __init__(self, id: TId = None):
        self._id = id
        self._requested_hash_code: int = None
    
    @property
    def id(self) -> TId:
        """Entity identifier"""
        return self._id
    
    @id.setter
    def id(self, value: TId):
        self._id = value
    
    def is_transient(self) -> bool:
        """Check if entity has been persisted"""
        return self._id is None or self._id == type(self._id)()
    
    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, EntityBase):
            return False
        
        if self is other:
            return True
        
        if type(self) != type(other):
            return False
        
        if self.is_transient() or other.is_transient():
            return False
        
        return self._id == other._id
    
    def __hash__(self) -> int:
        if not self.is_transient():
            if self._requested_hash_code is None:
                self._requested_hash_code = hash(self._id) ^ 31
            return self._requested_hash_code
        return super().__hash__()
    
    def __ne__(self, other: Any) -> bool:
        return not self.__eq__(other)


class GuidEntity(EntityBase[UUID]):
    """Entity with UUID/GUID as identifier"""
    
    def __init__(self, id: UUID = None):
        super().__init__(id)