using Microsoft.AspNetCore.Mvc;

namespace SwaggerDemo.Controllers;

[ApiController]
[Route("api/[controller]")]
public class TestController : ControllerBase
{
    [HttpGet]
    public IActionResult Get()
    {
        return Ok("Swagger Works");
    }
}