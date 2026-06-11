from abc import ABC, abstractmethod
from datetime import datetime
from typing import Optional


class IAuditableEntity(ABC):
    """Marker interface for entities that support auditing"""
    
    @property
    @abstractmethod
    def created_at(self) -> datetime:
        """When entity was created"""
        pass
    
    @property
    @abstractmethod
    def created_by(self) -> Optional[str]:
        """Who created the entity"""
        pass
    
    @property
    @abstractmethod
    def modified_at(self) -> Optional[datetime]:
        """When entity was last modified"""
        pass
    
    @property
    @abstractmethod
    def modified_by(self) -> Optional[str]:
        """Who last modified the entity"""
        pass