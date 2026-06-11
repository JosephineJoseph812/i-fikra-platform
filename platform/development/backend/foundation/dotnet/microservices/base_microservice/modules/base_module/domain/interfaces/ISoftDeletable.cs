using System;

namespace Foundation.Domain.Interfaces
{
    /// <summary>
    /// Marker interface for entities that support soft deletion
    /// </summary>
    public interface ISoftDeletable
    {
        bool IsDeleted { get; set; }
        DateTime? DeletedAt { get; set; }
        string DeletedBy { get; set; }
    }
}