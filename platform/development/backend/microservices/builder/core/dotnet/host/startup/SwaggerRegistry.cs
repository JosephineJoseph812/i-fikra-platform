using Microsoft.OpenApi.Models;

namespace Core.Host.Startup;

public static class SwaggerRegistry
{
    public static void RegisterSwagger(this IServiceCollection services)
    {
        services.AddSwaggerGen(options =>
        {
            options.SwaggerDoc("v1", new OpenApiInfo
            {
                Title = "Builder Microservice API",
                Version = "v1"
            });

         
            options.SwaggerDoc("generators", new OpenApiInfo
            {
                Title = "Generators Module API",
                Version = "v1"
            });

            options.SwaggerDoc("platforms", new OpenApiInfo
            {
                Title = "Platforms Module API",
                Version = "v1"
            });
        });
    }
}