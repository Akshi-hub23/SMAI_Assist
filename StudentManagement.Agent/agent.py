
import asyncio
import json
import re
from pathlib import Path

from openai import AsyncOpenAI
from agents import (
    Agent,
    Runner,
    OpenAIChatCompletionsModel,
    set_tracing_disabled,
)
from agents.mcp import MCPServerStdio


# ==================================================
# 1. PROJECT PATHS
# ==================================================

agent_folder = Path(__file__).resolve().parent
repo_root = agent_folder.parent

mcp_project = repo_root / "StudentManagement.MCP"

mcp_dll = (
    mcp_project
    / "bin"
    / "Debug"
    / "net10.0"
    / "StudentManagement.MCP.dll"
)


# ==================================================
# 2. OLLAMA CONFIGURATION
# ==================================================

ollama_client = AsyncOpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

set_tracing_disabled(True)

local_model = OpenAIChatCompletionsModel(
    model="llama3.2:1b",
    openai_client=ollama_client,
)


# ==================================================
# 3. MCP RESPONSE HANDLING
# ==================================================

def get_result_text(result):

    content = getattr(result, "content", None) or []

    text_parts = []

    for item in content:

        item_text = getattr(item, "text", None)

        if item_text:
            text_parts.append(item_text)

    return "\n".join(text_parts)


def parse_json_response(response_text):

    try:
        return json.loads(response_text)

    except json.JSONDecodeError:
        return None



def check_mcp_error(result):
    is_error = (
        getattr(result, "isError", False)
        or getattr(result, "is_error", False)
    )

    if is_error:
        error_message = get_result_text(result)

        raise RuntimeError(
            error_message or "MCP tool returned an error."
        )



# ==================================================
# 4. GET ALL STUDENTS
# ==================================================


async def get_students_from_mcp(server):
    result = await server.call_tool("get_students", {})

    check_mcp_error(result)

    response_text = get_result_text(result)

    try:
        students = json.loads(response_text)
    except json.JSONDecodeError:
        raise RuntimeError(
            "The Student API returned an invalid response."
        )

    # Check whether the MCP server returned an API error.
    if isinstance(students, dict) and students.get("status") == "ERROR":
        raise RuntimeError(
            students.get(
                "message",
                "Unable to retrieve student records."
            )
        )

    if not isinstance(students, list):
        raise RuntimeError(
            "Unexpected response received from the Student API."
        )

    return students



# ==================================================
# 5. GET STUDENT BY ID
# ==================================================

async def get_student_by_id_from_mcp(server, student_id):

    result = await server.call_tool(
        "get_student_by_id",
        {"id": student_id},
    )

    check_mcp_error(result)

    response_text = get_result_text(result)

    if not response_text:
        return None

    data = parse_json_response(response_text)

    if isinstance(data, dict):

        if data.get("status") == "ERROR":
            return None

        return data

    if "not found" in response_text.lower():
        return None

    return None


# ==================================================
# 6. FILTER BY DEPARTMENT
# ==================================================

async def filter_students_by_department(server, department):

    students = await get_students_from_mcp(server)

    matching_students = [
        student
        for student in students
        if str(student.get("department", "")).strip().upper()
        == department.upper()
    ]

    return matching_students


# ==================================================
# 7. FILTER BY YEAR
# ==================================================

async def filter_students_by_year(server, year):

    students = await get_students_from_mcp(server)

    matching_students = [
        student
        for student in students
        if str(student.get("year", "")).strip()
        == str(year)
    ]

    return matching_students


# ==================================================
# 8. DISPLAY STUDENT RECORDS
# ==================================================

def display_students(students):

    if not students:

        print("\nNo matching students found.")

        return

    for student in students:

        print("\n--------------------------------")

        print(f"ID         : {student.get('id')}")
        print(f"Name       : {student.get('name')}")
        print(f"Email      : {student.get('email')}")
        print(f"Department : {student.get('department')}")
        print(f"Year       : {student.get('year')}")
        print(f"Phone      : {student.get('phone')}")

    print("\n--------------------------------")

    print(f"Total students: {len(students)}")


# ==================================================
# 9. EXTRACT DEPARTMENT
# ==================================================

def extract_department(question):

    match = re.search(
        r"\b(CSE|ECE|IT)\b",
        question,
        re.IGNORECASE,
    )

    if match:
        return match.group(1).upper()

    return None


# ==================================================
# 10. EXTRACT YEAR
# ==================================================

def extract_year(question):

    match = re.search(
        r"\b(?:year|year number)\s*([1-4])\b"
        r"|\b(first|second|third|fourth)[ -]year\b",
        question,
        re.IGNORECASE,
    )

    if not match:
        return None

    if match.group(1):

        return int(match.group(1))

    year_words = {
        "first": 1,
        "second": 2,
        "third": 3,
        "fourth": 4,
    }

    return year_words[match.group(2).lower()]


# ==================================================
# 11. MAIN APPLICATION
# ==================================================

async def main():

    if not mcp_dll.exists():

        print("\nMCP Server DLL not found!")

        print("Build the MCP project first using dotnet build.")

        print(f"\nExpected location: {mcp_dll}")

        return

    print("\nStarting Student Management AI Assistant...")

    print("Using local Ollama model: llama3.2:1b")

    async with MCPServerStdio(
        name="Student Management MCP Server",
        params={
            "command": "dotnet",
            "args": [str(mcp_dll)],
            "cwd": str(mcp_project),
        },
        client_session_timeout_seconds=30,
    ) as server:

        agent = Agent(
            name="Student Management Assistant",

            instructions="""
            You are a Student Management AI Assistant.

            Rules:

            1. Always use MCP tools to retrieve student information.
            2. Never invent student records.
            3. Never invent student names, IDs, departments or emails.
            4. Only provide information returned by MCP tools.
            5. If a student does not exist, say Student not found.
            6. Use simple and clear English.
            """,

            model=local_model,

            mcp_servers=[server],
        )

        print("\nStudent Management AI Assistant is ready!")

        print("Type 'exit' to quit.")

        # ==========================================
        # USER QUERY LOOP
        # ==========================================

        while True:

            question = input("\nYou: ").strip()

            if question.lower() == "exit":

                print("\nGoodbye!")

                break

            if not question:
                continue

            try:

                question_lower = question.lower()

                # ----------------------------------
                # A. DEPARTMENT FILTER
                # ----------------------------------

                department = extract_department(question)

                if department and (
                    "student" in question_lower
                    or "department" in question_lower
                ):

                    print(
                        f"\nFetching {department} students..."
                    )

                    students = await filter_students_by_department(
                        server,
                        department,
                    )

                    print(
                        f"\nStudents from {department} department:"
                    )

                    display_students(students)

                    continue

                # ----------------------------------
                # B. YEAR FILTER
                # ----------------------------------

                year = extract_year(question)

                if year is not None and (
                    "student" in question_lower
                    or "year" in question_lower
                ):

                    print(f"\nFetching Year {year} students...")

                    students = await filter_students_by_year(
                        server,
                        year,
                    )

                    print(f"\nStudents from Year {year}:")

                    display_students(students)

                    continue

                # ----------------------------------
                # C. SHOW ALL STUDENTS
                # ----------------------------------

                if re.search(
                    r"\b(all|every)\s+students?\b",
                    question_lower,
                ):

                    print(
                        "\nFetching all students through MCP..."
                    )

                    students = await get_students_from_mcp(
                        server
                    )

                    print("\nAll student records:")

                    display_students(students)

                    continue

                # ----------------------------------
                # D. STUDENT COUNT
                # ----------------------------------

                if re.search(
                    r"\b(how many|count|total number)\b",
                    question_lower,
                ):

                    students = await get_students_from_mcp(
                        server
                    )

                    print(
                        f"\nTotal students: {len(students)}"
                    )

                    continue

                # ----------------------------------
                # E. STUDENT LOOKUP BY ID
                # ----------------------------------

                id_match = re.search(
                    r"\b(?:student\s*)?(?:id\s*)?(\d{3,})\b",
                    question,
                    re.IGNORECASE,
                )

                if id_match:

                    student_id = int(id_match.group(1))

                    print(
                        f"\nFetching student with ID {student_id}..."
                    )

                    student = await get_student_by_id_from_mcp(
                        server,
                        student_id,
                    )

                    if student is None:

                        print(
                            f"\nStudent with ID {student_id} "
                            "was not found."
                        )

                    else:

                        print("\nStudent details:")

                        display_students([student])

                    continue

                # ----------------------------------
                # F. GENERAL AI QUESTION
                # ----------------------------------

                print("\nAssistant is thinking...")

                result = await Runner.run(
                    agent,
                    question,
                )

                print("\nAssistant:", result.final_output)

            except Exception as error:

                print(
                    "\nError while processing your question:"
                )

                print(error)


# ==================================================
# 12. APPLICATION ENTRY POINT
# ==================================================

if __name__ == "__main__":

    try:

        asyncio.run(main())

    except KeyboardInterrupt:

        print("\nApplication stopped.")
