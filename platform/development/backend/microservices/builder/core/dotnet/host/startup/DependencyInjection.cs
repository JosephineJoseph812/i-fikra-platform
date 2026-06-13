namespace Core.Startup.dotnet;

public static class DependencyInjection
{
    public static void Register(IServiceCollection services)
    {
        services.AddHttpClient();
        services.AddLogging();

        // Register generator client
       // services.AddScoped<IGeneratorClient, GeneratorHttpClient>();

        ModuleRegistry.RegisterModules(services);
    }
}