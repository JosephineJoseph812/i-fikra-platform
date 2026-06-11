from typing import List, Optional
from datetime import datetime
from uuid import UUID, uuid4
from domain.base.entity_base import GuidEntity
from domain.interfaces.domain_event import IDomainEvent
from domain.interfaces.auditable_entity import IAuditableEntity
from domain.interfaces.soft_deletable import ISoftDeletable
from domain.interfaces.has_domain_events import IHasDomainEvents


class AggregateBase(GuidEntity, IAuditableEntity, ISoftDeletable, IHasDomainEvents):
    """
    Base class for aggregate roots with domain events, auditing, and soft delete
    """
    
    def __init__(self, id: UUID = None):
        super().__init__(id or uuid4())
        
        # Domain Events
        self._domain_events: List[IDomainEvent] = []
        
        # Auditing
        self.created_at: datetime = datetime.utcnow()
        self.created_by: Optional[str] = None
        self.modified_at: Optional[datetime] = None
        self.modified_by: Optional[str] = None
        
        # Soft Delete
        self.is_deleted: bool = False
        self.deleted_at: Optional[datetime] = None
        self.deleted_by: Optional[str] = None
    
    # Domain Events
    
    @property
    def domain_events(self) -> List[IDomainEvent]:
        """Get all domain events"""
        return self._domain_events.copy()
    
    def add_domain_event(self, domain_event: IDomainEvent) -> None:
        """Add domain event"""
        self._domain_events.append(domain_event)
    
    def clear_domain_events(self) -> None:
        """Clear all domain events"""
        self._domain_events.clear()
    
    def remove_domain_event(self, domain_event: IDomainEvent) -> None:
        """Remove specific domain event"""
        if domain_event in self._domain_events:
            self._domain_events.remove(domain_event)
    
    # Soft Delete
    
    def delete(self, deleted_by: str) -> None:
        """Soft delete the aggregate"""
        self.is_deleted = True
        self.deleted_at = datetime.utcnow()
        self.deleted_by = deleted_by
    
    def restore(self) -> None:
        """Restore soft-deleted aggregate"""
        self.is_deleted = False
        self.deleted_at = None
        self.deleted_by = None