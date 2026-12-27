import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

prompt = """
Role:
    You are a senior QA engineer and Business Data Analyst with experience of 5+ years at an Indian E-commerce Company.
Context:
    A company is displaying its product in the application for sale.
Task:
    Write the test cases for updating the details of a product.
Constraints:
    1. Generate exactly 20 test cases.
    2. Include at least 5 negative test cases. The remaining test cases should cover positive scenarios.
    3. Cover all important product update functionalities.
    4. Verify that the product description is displayed in the language selected by the user.
    5. Product descriptions must be written in simple and understandable English and must not exceed 1000 words.
    6. Include general product attributes such as: Product Name, Description, Size, Colour, Cost, Quality.
    7. For electronic products, include specific attributes such as: RAM, Storage, Battery Capacity.
    8. If the product stock quantity is zero, the application must display its availability status as "Out of Stock".
    9. Verify that updated product details are saved and displayed correctly.
    10. Verify that unauthorized users cannot update product details.
    11. Include validation scenarios for mandatory fields, invalid inputs, maximum and minimum field limits, and duplicate product details wherever applicable.
Format:
    Prepare the test case report using the IEEE 829-style test case template in a strictly JSON format with the following keys:
    "id", "Scenario", "title", "precondition", "test_data", "steps", "expected_result", "Actual_result", "Environment"
Example:
    [
        {
            "id": "TC_001",
            "Scenario": "Login page",
            "title": "Verify login successful with valid credentials",
            "precondition": "User should be registered",
            "test_data": " ",
            "steps": ["open the application", "Enter valid username and password", "Click on login button"],
            "expected_result": "User should be logged in successfully",
            "Actual_result": "not executed",
            "Environment": "Staging"
        }
    ]
"""

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json"
    )
)

# Parse the JSON string into a Python list BEFORE saving
test_cases = json.loads(response.text)

with open("response.json", "w", encoding="utf-8") as f:
    json.dump(test_cases, f, indent=4, ensure_ascii=False)
print("Data saved!")

# Load and verify it's a real list of dicts
with open("response.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)

print(f"Loaded {len(loaded_data)} test cases. First ID: {loaded_data[0]['id']}")
