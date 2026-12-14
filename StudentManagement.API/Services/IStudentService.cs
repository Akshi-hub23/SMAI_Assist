using StudentManagement.API.Models;

namespace StudentManagement.API.Services;

public interface IStudentService
{
    List<Student> GetAllStudents();
    Student? GetStudentById(int id);
}
