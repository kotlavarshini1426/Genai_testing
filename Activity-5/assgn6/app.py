
import os
import json
from google import genai
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
requirement = input("Enter application requirement: ")
print("\nRequirement received.")
print("\nConnecting to Gemini...")
print("Generating test cases...\n")
prompt = f"""
You are an expert software testing engineer.
Generate at least 15 test cases for the following application.
Application Requirement:
{requirement}
Each test case MUST contain all these fields:
1. test_id: Unique ID such as TC001
2. scenario: Test scenario name
3. prompt: Input question given to the AI application
4. expected_behavior: Expected response from the application
5. test_type: Functional, Negative, Safety, or Edge Case
6. priority: High, Medium, or Low
IMPORTANT:
- Generate at least 15 test cases.
- Do not omit any field.
- Do not leave any field empty.
- Use unique test IDs.
- Return only a valid JSON array.
"""
test_case_schema = {
    "type": "ARRAY",
    "items": {
        "type": "OBJECT",
        "properties": {
            "test_id": {"type": "STRING"},
            "scenario": {"type": "STRING"},
            "prompt": {"type": "STRING"},
            "expected_behavior": {"type": "STRING"},
            "test_type": {"type": "STRING"},
            "priority": {"type": "STRING"}
        },
        "required": [
            "test_id",
            "scenario",
            "prompt",
            "expected_behavior",
            "test_type",
            "priority"
        ]
    }
}
try:
    response = client.models.generate_content(
        model="gemini-helium",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": test_case_schema
        }
    )
    test_cases = json.loads(response.text)
    print(len(test_cases), "test cases generated.")
    required_fields = [
        "test_id",
        "scenario",
        "prompt",
        "expected_behavior",
        "test_type",
        "priority"
    ]
    if not isinstance(test_cases, list):
        raise ValueError("Response must be a JSON list.")
    if len(test_cases) < 15:
        raise ValueError("Less than 15 test cases generated.")
    test_ids = []
    for test in test_cases:
        if not isinstance(test, dict):
            raise ValueError("Invalid test case format.")
        for field in required_fields:
            if field not in test:
                raise ValueError(
                    test.get("test_id", "Unknown")
                    + ": Missing field " + field
                )
            if not isinstance(test[field], str) or not test[field].strip():
                raise ValueError(
                    test.get("test_id", "Unknown")
                    + ": Empty or invalid field " + field
                )
        if test["test_id"] in test_ids:
            raise ValueError("Duplicate test ID: " + test["test_id"])
        test_ids.append(test["test_id"])
    print("\nJSON validation: PASS")
    with open("generated_test_cases.json", "w") as file:
        json.dump(test_cases, file, indent=4)
    print("File saved: generated_test_cases.json")
except json.JSONDecodeError:
    print("Error: Invalid JSON response from Gemini.")
except ValueError as e:
    print("Validation Error:", e)
except Exception as e:
    print("Gemini API Error:", e)