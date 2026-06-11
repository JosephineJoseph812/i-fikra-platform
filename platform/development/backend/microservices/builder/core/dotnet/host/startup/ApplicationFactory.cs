namespace Core.Startup.dotnet;

public static class ApplicationFactory
{
    public static WebApplication Create(WebApplicationBuilder builder)
    {
        ConfigureServices(builder);
        var app = builder.Build();
        ConfigurePipeline(app);
        return app;
    }

    private static void ConfigureServices(WebApplicationBuilder builder)
    {
        DependencyInjection.Register(builder.Services);
        PresentationRegistry.Register(builder.Services);
        SwaggerRegistry.Register(builder.Services);
    }

    private static void ConfigurePipeline(WebApplication app)
    {
        MiddlewareRegistry.Register(app);
        PresentationRegistry.Map(app);
        SwaggerRegistry.Use(app);
    }
}