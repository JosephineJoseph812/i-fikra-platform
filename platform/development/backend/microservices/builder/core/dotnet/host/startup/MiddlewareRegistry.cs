namespace Core.Startup.dotnet;

public static class MiddlewareRegistry
{
    public static void Register(WebApplication app)
    {
        app.UseHttpsRedirection();
        app.UseRouting();
        app.UseAuthorization();
    }
}