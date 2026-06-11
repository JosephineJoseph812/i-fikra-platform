from abc import ABC
from datetime import datetime
from uuid import UUID, uuid4


class IDomainEvent(ABC):
    """Marker interface for domain events"""
    
    @property
    def event_id(self) -> UUID:
        """Event unique identifier"""
        raise NotImplementedError
    
    @property
    def occurred_on(self) -> datetime:
        """When the event occurred"""
        raise NotImplementedError


class DomainEventBase(IDomainEvent):
    """Base implementation for domain events"""
    
    def __init__(self):
        self._event_id = uuid4()
        self._occurred_on = datetime.utcnow()
    
    @property
    def event_id(self) -> UUID:
        return self._event_id
    
    @property
    def occurred_on(self) -> datetime:
        return self._occurred_on