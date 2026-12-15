
import asyncio
from pathlib import Path

from dotenv import load_dotenv
from agents import Agent, Runner
from agents.mcp import MCPServerStdio

# Load API key from .env
load_dotenv(Path(__file__).parent / ".env")

# Locate the C# MCP project
repo_root = Path(__file__).resolve().parent.parent
mcp_project = repo_root / "StudentManagement.MCP" / "StudentManagement.MCP.csproj"


async def main():
    async with MCPServerStdio(
        name="Student Management MCP Server",
        params={
            "command": "dotnet",
            "args": ["run", "--project", str(mcp_project)],
            "cwd": str(repo_root),
        },
        client_session_timeout_seconds=30,
    ) as server:

        agent = Agent(
            name="Student Management Assistant",
            instructions="""
            You are a Student Management Assistant.

            Use the available MCP tools to retrieve student information.

            Rules:
            1. Use get_students to retrieve all students.
            2. Use get_student_by_id to retrieve a student by ID.
            3. Never invent student records or details.
            4. If a student is not found, say so clearly.
            5. For department and year questions, retrieve all students
               and filter the actual returned records.
            6. Answer in simple, friendly English.
            """,
            model="gpt-4.1-mini",
            mcp_servers=[server],
        )

        print("Student Management AI Assistant is ready!")
        print("Type 'exit' to quit.")

        while True:
            question = input("\nYou: ").strip()

            if question.lower() == "exit":
                print("Goodbye!")
                break

            if not question:
                continue

            result = await Runner.run(agent, question)
            print("\nAssistant:", result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
