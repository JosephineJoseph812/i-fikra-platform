using System.Collections.Generic;

namespace Foundation.Domain.Interfaces
{
    /// <summary>
    /// Marker interface for aggregates that can raise domain events
    /// </summary>
    public interface IHasDomainEvents
    {
        IReadOnlyCollection<IDomainEvent> DomainEvents { get; }
        void ClearDomainEvents();
    }
}