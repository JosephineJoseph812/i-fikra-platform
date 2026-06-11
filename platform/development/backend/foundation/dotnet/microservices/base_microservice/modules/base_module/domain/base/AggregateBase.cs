using System;
using System.Collections.Generic;
using Foundation.Domain.Interfaces;

namespace Foundation.Domain.Base
{
    /// <summary>
    /// Base class for aggregate roots with domain events
    /// </summary>
    public abstract class AggregateBase<TId> : Entity<TId>, IHasDomainEvents
    {
        private readonly List<IDomainEvent> _domainEvents = new();

        public IReadOnlyCollection<IDomainEvent> DomainEvents => _domainEvents.AsReadOnly();

        protected AggregateBase()
        {
        }

        protected AggregateBase(TId id) : base(id)
        {
        }

        protected void AddDomainEvent(IDomainEvent domainEvent)
        {
            _domainEvents.Add(domainEvent);
        }

        public void ClearDomainEvents()
        {
            _domainEvents.Clear();
        }

        protected void RemoveDomainEvent(IDomainEvent domainEvent)
        {
            _domainEvents.Remove(domainEvent);
        }
    }

    /// <summary>
    /// Aggregate root with Guid ID, auditing, and soft delete support
    /// </summary>
    public abstract class AggregateBase : AggregateBase<Guid>, IAuditableEntity, ISoftDeletable
    {
        public DateTime CreatedAt { get; set; }
        public string CreatedBy { get; set; }
        public DateTime? ModifiedAt { get; set; }
        public string ModifiedBy { get; set; }
        public bool IsDeleted { get; set; }
        public DateTime? DeletedAt { get; set; }
        public string DeletedBy { get; set; }

        protected AggregateBase() : base()
        {
            Id = Guid.NewGuid();
            CreatedAt = DateTime.UtcNow;
        }

        protected AggregateBase(Guid id) : base(id)
        {
            CreatedAt = DateTime.UtcNow;
        }

        /// <summary>
        /// Soft delete the aggregate
        /// </summary>
        public virtual void Delete(string deletedBy)
        {
            IsDeleted = true;
            DeletedAt = DateTime.UtcNow;
            DeletedBy = deletedBy;
        }

        /// <summary>
        /// Restore soft-deleted aggregate
        /// </summary>
        public virtual void Restore()
        {
            IsDeleted = false;
            DeletedAt = null;
            DeletedBy = null;
        }
    }
}