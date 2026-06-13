using Microsoft.AspNetCore.Mvc;
using Core.Startup.dotnet.Models;

namespace Core.Startup.dotnet.Controllers;

[ApiController]
[Route("api/[controller]")]
public class EmployeeController : ControllerBase
{
    [HttpGet]
    public IActionResult GetEmployees()
    {
        var employees = new List<Employee>
        {
            new Employee
            {
                Id = 1,
                Name = "Mahmoud",
                Salary = 10000
            }
        };

        return Ok(employees);
    }
}