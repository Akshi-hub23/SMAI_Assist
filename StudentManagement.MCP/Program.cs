
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using StudentManagement.MCP.Services;

var builder = Host.CreateApplicationBuilder(args);

// Send logs to stderr so stdout remains available for MCP communication.
builder.Logging.AddConsole(options =>
{
    options.LogToStandardErrorThreshold = LogLevel.Trace;
});

// Register the API service with HttpClient.
builder.Services.AddHttpClient<StudentApiService>(client =>
{
    string baseUrl =
        builder.Configuration["StudentApi:BaseUrl"]
        ?? "http://localhost:5000/";

    client.BaseAddress = new Uri(baseUrl);
});

// Register MCP server and its tools.
builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();

await builder.Build().RunAsync();
