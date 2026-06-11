using MediatR;

namespace Foundation.Application.Interfaces
{
    /// <summary>
    /// Marker interface for commands (CQRS write operations)
    /// </summary>
    public interface ICommand : IRequest
    {
    }

    /// <summary>
    /// Command with return value
    /// </summary>
    public interface ICommand<out TResponse> : IRequest<TResponse>
    {
    }
}