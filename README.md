# Student Management AI Assistant

An AI-powered assistant that lets users retrieve student information using natural-language queries.

Built with **ASP.NET Core Web API (C#)**, a **C# MCP Server**, and a **Python AI Agent**, this project demonstrates how an **AI Agent, Model Context Protocol (MCP), and a REST API** work together to give intelligent access to application data.

---

## 1. Project Overview

Instead of manually calling API endpoints or searching through records, users can simply ask:

- Show all students.
- Find student with ID 101.
- Show students from the CSE department.
- Find students from the third year.
- Display the email address of student 102.
- How many students are there?

The AI agent understands the request, selects the appropriate MCP tool, retrieves data through the REST API, and presents the result in a friendly format.

## 2. Project Objectives

- Create a simple ASP.NET Core Web API with GET operations.
- Create an MCP Server in C# and expose the API as MCP tools.
- Develop a Python AI Agent and connect it to the MCP Server.
- Understand the complete AI Agent → MCP → REST API workflow.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Backend API | ASP.NET Core Web API |
| Programming Language | C# |
| MCP Server | C# MCP SDK (`ModelContextProtocol` NuGet package) |
| AI Agent | Python |
| AI Framework | OpenAI Agents SDK (`openai-agents`) |
| Data Storage | In-memory C# `List<Student>` |
| API Testing | Swagger / Postman |
| MCP Testing | MCP Inspector |
| Version Control | Git, GitHub |

> **Note:** No database is required. Student records live in memory and **reset every time the API restarts**.

## 4. System Architecture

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
          GET /api/students
          GET /api/students/{id}
                    |
                    v
          In-Memory Student Data
```

### How It Works

1. The user submits a question to the AI agent.
2. The agent discovers the available MCP tools and selects the right one.
3. The MCP client sends the tool request to the MCP server.
4. The MCP server calls the matching REST API endpoint using `HttpClient`.
5. The API reads the student data from the in-memory list.
6. The response travels back through the MCP server to the agent.
7. The agent presents the result in natural language.

> **Important:** The MCP server never accesses student data directly. It always goes through the REST API.

## 5. Student Data Model

| Property | Data Type | Description |
|---|---|---|
| Id | int | Unique student ID |
| Name | string | Student name |
| Email | string | Student email address |
| Department | string | Student department |
| Year | int | Current academic year |
| Phone | string | Student phone number |

### Sample Student Records

| ID | Name | Email | Department | Year | Phone |
|---|---|---|---|---|---|
| 101 | Arun | arun@example.com | CSE | 3 | 9876543210 |
| 102 | Priya | priya@example.com | ECE | 2 | 9876543211 |
| 103 | Ravi | ravi@example.com | IT | 4 | 9876543212 |
| 104 | Karthik | karthik@example.com | CSE | 3 | 9876543213 |
| 105 | Divya | divya@example.com | ECE | 1 | 9876543214 |

> Phone numbers above are dummy values for demonstration only.

## 6. REST API Endpoints

Version 1.0 supports GET operations only.

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/students` | Retrieve all students |
| GET | `/api/students/{id}` | Retrieve a student by ID (returns `404 Not Found` if the ID does not exist) |

### Example Requests

```http
GET /api/students
GET /api/students/101
```

### Example JSON Response (`GET /api/students/101`)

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

## 7. MCP Server Tools

| Tool Name | Input | Description |
|---|---|---|
| `get_students` | none | Calls `GET /api/students` and returns all student records |
| `get_student_by_id` | `id` (int) | Calls `GET /api/students/{id}` and returns one student |

- Both tools use `HttpClient` to call the REST API.
- If the API is unreachable or the student is not found, the tool returns a clear, meaningful error message instead of crashing.

## 8. AI Agent Capabilities

The Python agent (OpenAI Agents SDK) is responsible for:

- Understanding natural-language questions
- Identifying the required operation
- Selecting and executing the correct MCP tool
- Processing the returned records
- Generating a friendly natural-language response

### Supported Queries

| User Query | Expected Action |
|---|---|
| Show all students | Calls `get_students` |
| Find student 101 | Calls `get_student_by_id` |
| Show student 102 details | Calls `get_student_by_id` |
| Find students from CSE | Calls `get_students`, then filters by department |
| Find third-year students | Calls `get_students`, then filters by year |
| How many students are there? | Calls `get_students`, then counts the records |

> **Rule:** The agent must use the MCP tools to get real student data and **must never invent student records**. If a tool returns an error or no result, the agent should say so honestly.

> **Note:** In v1.0 department/year filtering and counting are done by the agent after fetching all students. Dedicated filter endpoints (e.g. `GET /api/students?department=CSE`) are listed under Future Enhancements.

### Example Interaction

**User:** Show all students.

1. **AI Agent** selects `get_students`.
2. **MCP Server** calls `GET /api/students`.
3. **REST API** returns the records.
4. **AI Agent** replies:

```text
Here are the student records:

1. Arun    - CSE - Year 3
2. Priya   - ECE - Year 2
3. Ravi    - IT  - Year 4
4. Karthik - CSE - Year 3
5. Divya   - ECE - Year 1

Total Students: 5
```

## 9. Project Structure

```text
StudentManagementAI/
│
├── StudentManagement.API/
│   ├── Models/
│   │   └── Student.cs
│   ├── Controllers/
│   │   └── StudentsController.cs
│   ├── Services/
│   │   ├── IStudentService.cs
│   │   └── StudentService.cs
│   ├── Program.cs
│   └── appsettings.json
│
├── StudentManagement.MCP/
│   ├── Tools/
│   │   └── StudentTools.cs
│   ├── Services/
│   │   └── StudentApiService.cs
│   ├── Program.cs
│   └── appsettings.json          # API base URL lives here
│
├── StudentManagement.Agent/
│   ├── agent.py
│   ├── requirements.txt
│   └── .env.example
│
├── docs/
│   └── architecture.md
│
├── .gitignore
└── README.md
```

## 10. Setup and Execution

### Prerequisites

- .NET SDK
- Python 3.10 or later
- Visual Studio or Visual Studio Code
- Git
- Node.js (only needed to run MCP Inspector)
- Postman (optional)
- An OpenAI API key

### Step 1: Run the REST API

```bash
cd StudentManagement.API
dotnet run
```

Open the Swagger URL shown in the terminal and test:

```http
GET /api/students
GET /api/students/101
```

Note the base URL and port the API is running on. The MCP server needs it.

### Step 2: Configure and Test the MCP Server

Set the API base URL in `StudentManagement.MCP/appsettings.json` so it matches the URL from Step 1.

```bash
cd StudentManagement.MCP
dotnet run
```

Verify that the server starts and registers `get_students` and `get_student_by_id`. To inspect the tools interactively:

```bash
npx @modelcontextprotocol/inspector dotnet run --project StudentManagement.MCP
```

> **Transport note:** If the agent connects over **stdio**, the agent launches the MCP server itself, so you do not need to keep Step 2 running in a separate terminal. If you use an **HTTP** transport, start the MCP server first and point the agent to its URL. The REST API from Step 1 must be running in both cases.

### Step 3: Run the AI Agent

```bash
cd StudentManagement.Agent
python -m venv venv
```

Activate the virtual environment:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your `.env` file from the template and add your key:

```bash
cp .env.example .env      # Windows: copy .env.example .env
# then edit .env and set OPENAI_API_KEY=your_key_here
```

> Never commit `.env` to Git. Make sure it is listed in `.gitignore`.

Run the agent:

```bash
python agent.py
```

Try asking:

```text
Show all students.
Find student 101.
Show all students from the CSE department.
```

## 11. Application Workflow

1. Start the ASP.NET Core Web API.
2. The API exposes `GET /api/students` and `GET /api/students/{id}`.
3. Start the MCP Server (or let the agent launch it over stdio).
4. The MCP Server registers `get_students` and `get_student_by_id`.
5. Start the Python AI Agent and connect it to the MCP Server.
6. The user asks a question.
7. The agent selects the tool, the MCP Server calls the API, and the API returns the records.
8. The agent displays the result.

## 12. Testing

| Test Case | Expected Result |
|---|---|
| Call `GET /api/students` | Returns all student records |
| Call `GET /api/students/{valid id}` | Returns the requested student |
| Call `GET /api/students/{invalid id}` | Returns `404` / student-not-found response |
| Start MCP Server | Registers `get_students` and `get_student_by_id` |
| Execute MCP tools (MCP Inspector) | Retrieves records through the REST API |
| Ask agent to show all students | Displays all student information |
| Ask agent for students from CSE | Displays only matching students |
| Ask agent how many students exist | Returns the correct count |
| Ask agent for a non-existent student | Replies that the student was not found, with no invented data |
| API unavailable | Returns a meaningful error message |

## 13. Development Roadmap

- [ ] Create GitHub repository and project structure
- [ ] Create Student model and sample data
- [ ] Implement `GET /api/students` and `GET /api/students/{id}`
- [ ] Test the API using Swagger
- [ ] Create the C# MCP Server
- [ ] Register `get_students` and `get_student_by_id` tools
- [ ] Connect the MCP Server to the REST API
- [ ] Test MCP tools using MCP Inspector
- [ ] Develop the Python AI Agent
- [ ] Connect the AI Agent to the MCP Server
- [ ] Test natural-language queries
- [ ] Complete documentation

## 14. Future Enhancements

- Add filter endpoints (e.g. by department or year) so filtering happens in the API.
- Add POST, PUT, and DELETE APIs to register, update, and remove students.
- Integrate PostgreSQL or SQL Server for persistent storage.
- Develop a React-based frontend.
- Add authentication and authorization.
- Deploy the API and MCP server.

## 15. Learning Outcomes

- REST API development using ASP.NET Core
- C# programming fundamentals
- HTTP GET operations and `HttpClient` integration
- MCP server creation, tool registration, and execution
- Python AI agent development with the OpenAI Agents SDK
- LLM-based tool selection
- Communication between AI agents and external services

---

**Project Name:** Student Management AI Assistant
**Project Type:** AI Agent and MCP Integration
**Current Version:** 1.0 – Read-Only Student Information Retrieval
**Primary Objective:** Demonstrate how an AI agent can retrieve application data through an MCP server connected to an ASP.NET Core REST API.
