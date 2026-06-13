using Core.Startup.dotnet;

var builder = WebApplication.CreateBuilder(args);

//builder.Services.RegisterSwagger();

var app = ApplicationFactory.Create(builder);

app.MapGet("/test", () => "working");
app.Run();