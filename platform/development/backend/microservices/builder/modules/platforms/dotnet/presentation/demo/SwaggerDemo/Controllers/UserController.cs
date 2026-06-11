using Microsoft.AspNetCore.Mvc;
using SwaggerDemo.Models;

namespace SwaggerDemo.Controllers;

[ApiController]
[Route("api/[controller]")]
// [ApiExplorerSettings(GroupName = "users")]
public class UsersController : ControllerBase
{
    [HttpGet]
    public IActionResult Get()
    {
        return Ok(new List<User>
        {
            new()
            {
                Id = 1,
                Name = "Jogy"
            }
        });
    }

    [HttpPost]
    public IActionResult Create(User user)
    {
        return Ok(user);
    }
}