using StudentManagement.API.Models;

namespace StudentManagement.API.Services;

public class StudentService : IStudentService
{
    private readonly List<Student> _students = new()
    {
        new Student { Id = 101, Name = "Arun", Email = "arun@example.com", Department = "CSE", Year = 3, Phone = "9876543210" },
        new Student { Id = 102, Name = "Priya", Email = "priya@example.com", Department = "ECE", Year = 2, Phone = "9876543211" },
        new Student { Id = 103, Name = "Ravi", Email = "ravi@example.com", Department = "IT", Year = 4, Phone = "9876543212" },
        new Student { Id = 104, Name = "Karthik", Email = "karthik@example.com", Department = "CSE", Year = 3, Phone = "9876543213" },
        new Student { Id = 105, Name = "Divya", Email = "divya@example.com", Department = "ECE", Year = 1, Phone = "9876543214" }
    };

    public List<Student> GetAllStudents() => _students;

    public Student? GetStudentById(int id) =>
        _students.FirstOrDefault(student => student.Id == id);
}
