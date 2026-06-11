using System;

namespace Foundation.Domain.Base
{
    /// <summary>
    /// Base implementation for domain events
    /// </summary>
    public abstract class DomainEventBase : IDomainEvent
    {
        public Guid EventId { get; private set; }
        public DateTime OccurredOn { get; private set; }

        protected DomainEventBase()
        {
            EventId = Guid.NewGuid();
            OccurredOn = DateTime.UtcNow;
        }
    }
}