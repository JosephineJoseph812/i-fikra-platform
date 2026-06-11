using System;

namespace Foundation.Domain.Exceptions
{
    /// <summary>
    /// Exception thrown when a business rule is violated
    /// </summary>
    public class RuleValidationException : DomainException
    {
        public string RuleName { get; }
        public string Details { get; }

        public RuleValidationException(string ruleName, string details)
            : base($"Rule '{ruleName}' was violated: {details}")
        {
            RuleName = ruleName;
            Details = details;
        }
    }
}