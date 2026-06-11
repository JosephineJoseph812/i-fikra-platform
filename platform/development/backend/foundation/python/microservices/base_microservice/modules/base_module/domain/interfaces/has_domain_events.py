from abc import ABC, abstractmethod
from typing import List
from domain.interfaces.domain_event import IDomainEvent


class IHasDomainEvents(ABC):
    """Marker interface for aggregates that can raise domain events"""
    
    @property
    @abstractmethod
    def domain_events(self) -> List[IDomainEvent]:
        """Get all domain events"""
        pass
    
    @abstractmethod
    def clear_domain_events(self) -> None:
        """Clear all domain events"""
        pass