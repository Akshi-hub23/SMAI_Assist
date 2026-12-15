
using System.Net;
using System.Net.Http;

namespace StudentManagement.MCP.Services;

public class StudentApiService
{
    private readonly HttpClient _httpClient;

    public StudentApiService(HttpClient httpClient)
    {
        _httpClient = httpClient;
    }

    public async Task<string> GetStudentsAsync()
    {
        using HttpResponseMessage response =
            await _httpClient.GetAsync("api/students");

        response.EnsureSuccessStatusCode();

        return await response.Content.ReadAsStringAsync();
    }

    public async Task<string> GetStudentByIdAsync(int id)
    {
        using HttpResponseMessage response =
            await _httpClient.GetAsync($"api/students/{id}");

        if (response.StatusCode == HttpStatusCode.NotFound)
        {
            return $"Student with ID {id} was not found.";
        }

        response.EnsureSuccessStatusCode();

        return await response.Content.ReadAsStringAsync();
    }
}
