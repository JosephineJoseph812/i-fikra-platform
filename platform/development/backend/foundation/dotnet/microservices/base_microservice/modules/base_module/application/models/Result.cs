using System.Collections.Generic;
using System.Linq;

namespace Foundation.Application.Models
{
    /// <summary>
    /// Result pattern implementation for operation outcomes
    /// </summary>
    public class Result
    {
        public bool IsSuccess { get; protected set; }
        public bool IsFailure => !IsSuccess;
        public IEnumerable<Error> Errors { get; protected set; }

        protected Result(bool isSuccess, IEnumerable<Error> errors)
        {
            IsSuccess = isSuccess;
            Errors = errors ?? Enumerable.Empty<Error>();
        }

        public static Result Success() => new(true, null);

        public static Result Failure(params Error[] errors) => new(false, errors);

        public static Result Failure(string errorMessage) 
            => new(false, new[] { new Error(errorMessage) });
    }

    /// <summary>
    /// Result with data payload
    /// </summary>
    public class Result<T> : Result
    {
        public T Data { get; private set; }

        private Result(bool isSuccess, T data, IEnumerable<Error> errors) 
            : base(isSuccess, errors)
        {
            Data = data;
        }

        public static Result<T> Success(T data) => new(true, data, null);

        public new static Result<T> Failure(params Error[] errors) 
            => new(false, default, errors);

        public new static Result<T> Failure(string errorMessage) 
            => new(false, default, new[] { new Error(errorMessage) });
    }
}