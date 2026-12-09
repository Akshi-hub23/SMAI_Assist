# Student Management AI Assistant

An AI-powered Student Management Assistant that allows users to retrieve student information using natural-language queries.

This project demonstrates how an **AI Agent, Model Context Protocol (MCP), and REST API** work together to provide intelligent access to application data.

## 1. Project Overview

The Student Management AI Assistant allows users to ask questions about student records in natural language.

Instead of manually searching through student records or calling API endpoints, users can simply ask the AI agent questions such as:

- Show all students.
- Find student with ID 101.
- Show students from the CSE department.
- Find students from the third year.
- Display the email address of student 102.

The AI agent understands the request, selects the appropriate MCP tool, retrieves information through the REST API, and presents the result in natural language.

## 2. Project Architecture

The application follows this architecture:

```text
                  User
                    |
                    v
              AI Agent
             (Python)
                    |
                    v
              MCP Client
                    |
                    v
              MCP Server
               (C#)
                    |
                    v
          ASP.NET Core Web API
                    |
                    v
          In-Memory Student Data
```

### How It Works

1. The user submits a question to the AI agent.
2. The AI agent understands the user's request.
3. The agent discovers and selects the appropriate MCP tool.
4. The MCP client sends the tool request to the MCP server.
5. The MCP server calls the corresponding REST API endpoint.
6. The API retrieves student information from the in-memory data list.
7. The API response is returned through the MCP server to the AI agent.
8. The AI agent presents the information in a user-friendly format.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Backend API | ASP.NET Core Web API |
| Programming Language | C# |
| MCP Server | C# MCP SDK |
| AI Agent | Python |
| AI Framework | OpenAI Agents SDK |
| Data Storage | In-Memory List |
| API Testing | Swagger / Postman |
| MCP Testing | MCP Inspector |

**Note:** This project does not require a database. Student records are stored in an in-memory C# List. The sample data resets when the API application restarts.

## 4. Student Data Model

The application uses a Student model with the following properties:

| Property | Data Type | Description |
|---|---|---|
| Id | int | Unique student ID |
| Name | string | Student name |
| Email | string | Student email address |
| Department | string | Student department |
| Year | int | Current academic year |
| Phone | string | Student phone number |

### Sample Student Records

| ID | Name | Department | Year |
|---|---|---|---|
| 101 | Arun | CSE | 3 |
| 102 | Priya | ECE | 2 |
| 103 | Ravi | IT | 4 |
| 104 | Karthik | CSE | 3 |
| 105 | Divya | ECE | 1 |

## 5. REST API Endpoints

The initial version supports only GET operations.

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/students` | Retrieve all students |
| GET | `/api/students/{id}` | Retrieve a student by ID |

### Example Requests

**Get All Students**

```http
GET /api/students
```

**Get Student by ID**

```http
GET /api/students/101
```

### Example JSON Response

```json
{
  "id": 101,
  "name": "Arun",
  "email": "arun@example.com",
  "department": "CSE",
  "year": 3,
  "phone": "9876543210"
}
```

## 6. MCP Server Tools

The MCP server exposes the following tools:

| Tool Name | Description |
|---|---|
| `get_students` | Retrieves all student records |
| `get_student_by_id` | Retrieves student information using a student ID |

These tools communicate with the ASP.NET Core Web API using HTTP requests.

## 7. AI Agent Capabilities

The Python-based AI agent allows users to interact with student information using natural language.

### Supported Queries

| User Query | Expected Action |
|---|---|
| Show all students | Calls `get_students` |
| Find student 101 | Calls `get_student_by_id` |
| Show student 102 details | Calls `get_student_by_id` |
| Find students from CSE | Retrieves students and filters by department |
| How many students are there? | Retrieves students and counts the records |

The AI agent must use the MCP tools to retrieve actual student information and must not invent student records.

## 8. Project Structure

```text
StudentManagementAI/
│
├── StudentManagement.API/
│   ├── Models/
│   │   └── Student.cs
│   ├── Controllers/
│   │   └── StudentsController.cs
│   ├── Services/
│   │   └── StudentService.cs
│   └── Program.cs
│
├── StudentManagement.MCP/
│   ├── Tools/
│   │   └── StudentTools.cs
│   ├── Services/
│   │   └── StudentApiService.cs
│   └── Program.cs
│
├── StudentManagement.Agent/
│   ├── agent.py
│   ├── requirements.txt
│   └── .env.example
│
└── README.md
```

## 9. Setup and Execution

### Prerequisites

Install the following:

- .NET SDK
- Python
- Visual Studio or Visual Studio Code
- Git
- Postman (optional)

### Step 1: Run the REST API

Navigate to the API project directory:

```bash
cd StudentManagement.API
```

Run the application:

```bash
dotnet run
```

Open the Swagger URL displayed in the terminal.

Test the GET endpoints:

```http
GET /api/students
GET /api/students/101
```

### Step 2: Run the MCP Server

Navigate to the MCP project:

```bash
cd StudentManagement.MCP
```

Run the MCP server using the configured transport.

```bash
dotnet run
```

Verify that the MCP server starts successfully and exposes the student retrieval tools.

### Step 3: Run the AI Agent

Navigate to the agent project:

```bash
cd StudentManagement.Agent
```

Create and activate a Python virtual environment, then install dependencies:

```bash
python -m venv venv
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Configure your OpenAI API key in the environment.

Run the agent:

```bash
python agent.py
```

Ask questions such as:

```text
Show all students.

Find student 101.

Show all students from the CSE department.
```

## 10. Testing

The following test cases are included:

| Test Case | Expected Result |
|---|---|
| Retrieve all students | Returns all student records |
| Retrieve student by valid ID | Returns the requested student |
| Retrieve student by invalid ID | Returns a student-not-found response |
| Filter students by department | Displays matching students |
| Count students | Returns the correct number of records |

## 11. Future Enhancements

The project can be extended with additional functionality:

- Add POST API to register students.
- Add PUT API to update student details.
- Add DELETE API to remove student records.
- Integrate PostgreSQL or SQL Server.
- Develop a React-based frontend.
- Add authentication and authorization.
- Deploy the MCP server and API.

## 12. Learning Outcomes

This project demonstrates practical understanding of:

- REST API development using ASP.NET Core.
- C# application development.
- MCP server creation.
- MCP tool registration and execution.
- AI agent development.
- LLM-based tool selection.
- API integration using HttpClient.
- Communication between AI agents and external services.

---

**Project Name:** Student Management AI Assistant

**Project Type:** AI Agent and MCP Integration

**Current Version:** 1.0 – Read-Only Student Information Retrieval

**Primary Objective:** Demonstrate how an AI agent can retrieve application data through an MCP server connected to an ASP.NET Core REST API.
