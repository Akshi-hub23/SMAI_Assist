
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
        try
        {
            using HttpResponseMessage response =
                await _httpClient.GetAsync("api/students");

            response.EnsureSuccessStatusCode();

            return await response.Content.ReadAsStringAsync();
        }
        catch (HttpRequestException ex)
        {
            return CreateErrorResponse(ex);
        }
        catch (TaskCanceledException)
        {
            return CreateTimeoutResponse();
        }
    }

    public async Task<string> GetStudentByIdAsync(int id)
    {
        try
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
        catch (HttpRequestException ex)
        {
            return CreateErrorResponse(ex);
        }
        catch (TaskCanceledException)
        {
            return CreateTimeoutResponse();
        }
    }

    private static string CreateErrorResponse(HttpRequestException ex)
    {
        if (ex.StatusCode.HasValue)
        {
            return System.Text.Json.JsonSerializer.Serialize(new
            {
                status = "ERROR",
                message = $"Student API returned HTTP {(int)ex.StatusCode.Value}."
            });
        }

        return System.Text.Json.JsonSerializer.Serialize(new
        {
            status = "ERROR",
            message = "Unable to connect to the Student API. Please check whether the API is running."
        });
    }

    private static string CreateTimeoutResponse()
    {
        return System.Text.Json.JsonSerializer.Serialize(new
        {
            status = "ERROR",
            message = "The Student API request timed out. Please try again."
        });
    }
}
