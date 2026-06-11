using System;
using System.Collections.Generic;

namespace Foundation.Domain.Base
{
    /// <summary>
    /// Base class for all entities with strongly-typed identifier
    /// </summary>
    /// <typeparam name="TId">Type of the entity identifier</typeparam>
    public abstract class EntityBase<TId> : IEquatable<EntityBase<TId>>
    {
        public TId Id { get; protected set; }

        private int? _requestedHashCode;

        protected EntityBase()
        {
        }

        protected EntityBase(TId id)
        {
            Id = id;
        }

        /// <summary>
        /// Checks if entity has been persisted (has a non-default ID)
        /// </summary>
        public bool IsTransient()
        {
            return EqualityComparer<TId>.Default.Equals(Id, default);
        }

        public override bool Equals(object obj)
        {
            if (obj is not EntityBase<TId> entity)
                return false;

            if (ReferenceEquals(this, obj))
                return true;

            if (GetType() != obj.GetType())
                return false;

            if (entity.IsTransient() || IsTransient())
                return false;

            return EqualityComparer<TId>.Default.Equals(entity.Id, Id);
        }

        public bool Equals(EntityBase<TId> other)
        {
            return Equals((object)other);
        }

        public override int GetHashCode()
        {
            if (!IsTransient())
            {
                if (!_requestedHashCode.HasValue)
                    _requestedHashCode = Id.GetHashCode() ^ 31;

                return _requestedHashCode.Value;
            }

            return base.GetHashCode();
        }

        public static bool operator ==(EntityBase<TId> left, EntityBase<TId> right)
        {
            return Equals(left, null) ? Equals(right, null) : left.Equals(right);
        }

        public static bool operator !=(EntityBase<TId> left, EntityBase<TId> right)
        {
            return !(left == right);
        }
    }

    /// <summary>
    /// Entity with Guid as default identifier type
    /// </summary>
    public abstract class Entity : EntityBase<Guid>
    {
        protected Entity() : base()
        {
        }

        protected Entity(Guid id) : base(id)
        {
        }
    }
}