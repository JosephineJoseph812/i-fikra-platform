namespace Core.Startup.dotnet;

public static class PresentationRegistry
{
    public static void Register(IServiceCollection services)
    {
        services.AddControllers();
        services.AddEndpointsApiExplorer();
    }

    public static void Map(WebApplication app)
    {
        app.MapControllers();
    }
}