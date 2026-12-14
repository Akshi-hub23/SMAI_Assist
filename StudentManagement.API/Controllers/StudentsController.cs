
using Microsoft.AspNetCore.Mvc;
using StudentManagement.API.Models;
using StudentManagement.API.Services;

namespace StudentManagement.API.Controllers;

[ApiController]
[Route("api/[controller]")]
public class StudentsController : ControllerBase
{
    private readonly IStudentService _studentService;

    public StudentsController(IStudentService studentService)
    {
        _studentService = studentService;
    }

    [HttpGet]
    public ActionResult<List<Student>> GetAllStudents()
    {
        return Ok(_studentService.GetAllStudents());
    }

    [HttpGet("{id}")]
    public ActionResult<Student> GetStudentById(int id)
    {
        var student = _studentService.GetStudentById(id);

        if (student == null)
        {
            return NotFound();
        }

        return Ok(student);
    }
}
