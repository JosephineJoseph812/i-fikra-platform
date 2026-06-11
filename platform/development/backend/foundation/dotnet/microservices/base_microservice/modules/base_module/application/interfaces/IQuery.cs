using MediatR;

namespace Foundation.Application.Interfaces
{
    /// <summary>
    /// Marker interface for queries (CQRS read operations)
    /// </summary>
    public interface IQuery<out TResponse> : IRequest<TResponse>
    {
    }
}