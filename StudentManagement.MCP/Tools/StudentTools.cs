
using ModelContextProtocol.Server;
using StudentManagement.MCP.Services;
using System.ComponentModel;

namespace StudentManagement.MCP.Tools;

[McpServerToolType]
public static class StudentTools
{
    [McpServerTool]
    [Description("Gets all students from the Student Management API.")]
    public static Task<string> get_students(
        StudentApiService studentApiService)
    {
        return studentApiService.GetStudentsAsync();
    }

    [McpServerTool]
    [Description("Gets a student by their ID from the Student Management API.")]
    public static Task<string> get_student_by_id(
        [Description("The ID of the student to retrieve")] int id,
        StudentApiService studentApiService)
    {
        return studentApiService.GetStudentByIdAsync(id);
    }
}
