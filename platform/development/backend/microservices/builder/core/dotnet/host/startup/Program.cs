using Core.Startup.dotnet;
using Core.Startup.dotnet.Modules;

var builder = WebApplication.CreateBuilder(args);

builder.Services.RegisterSwagger(); 

var app = ApplicationFactory.Create(builder);

app.Run();