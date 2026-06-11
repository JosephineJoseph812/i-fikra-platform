using System;
using System.Collections.Generic;
using System.Linq;

namespace Foundation.Domain.Base
{
    /// <summary>
    /// Base class for value objects following DDD principles
    /// Value objects are immutable and compared by value equality
    /// </summary>
    public abstract class ValueObjectBase
    {
        protected static bool EqualOperator(ValueObjectBase left, ValueObjectBase right)
        {
            if (left is null ^ right is null)
                return false;

            return left?.Equals(right) != false;
        }

        protected static bool NotEqualOperator(ValueObjectBase left, ValueObjectBase right)
        {
            return !EqualOperator(left, right);
        }

        /// <summary>
        /// Returns components that define equality for this value object
        /// </summary>
        protected abstract IEnumerable<object> GetEqualityComponents();

        public override bool Equals(object obj)
        {
            if (obj == null || obj.GetType() != GetType())
                return false;

            var other = (ValueObjectBase)obj;
            return GetEqualityComponents().SequenceEqual(other.GetEqualityComponents());
        }

        public override int GetHashCode()
        {
            return GetEqualityComponents()
                .Select(x => x?.GetHashCode() ?? 0)
                .Aggregate((x, y) => x ^ y);
        }

        public static bool operator ==(ValueObjectBase left, ValueObjectBase right)
        {
            return EqualOperator(left, right);
        }

        public static bool operator !=(ValueObjectBase left, ValueObjectBase right)
        {
            return NotEqualOperator(left, right);
        }

        /// <summary>
        /// Creates a shallow copy of the value object
        /// </summary>
        public ValueObjectBase GetCopy()
        {
            return (ValueObjectBase)MemberwiseClone();
        }
    }
}