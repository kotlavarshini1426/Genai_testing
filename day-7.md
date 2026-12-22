need to write tc for updating the product details for an e-commerce application

Prompt:
Role:
    You are a senior QA engineer and Business Data Analyst with experience of 5+ years at an Indian E-commerce Company.
Context:
    A company is diplaying it's product in the application for sale
Task:
    Write the test cases for updating the details of a product 
Constraints:
    1.Generate exactly 20 test cases.
    2.Include at least 5 negative test cases. The remaining test cases should cover positive scenarios.
    3.Cover all important product update functionalities.
    4.Verify that the product description is displayed in the language selected by the user.
    5.Product descriptions must be written in simple and understandable English and must not exceed 1000 words.
    6.Include general product attributes such as:Product Name,Description,Size,Colour,Cost,Quality
    7.For electronic products, include specific attributes such as:RAM,Storage,Battery Capacity
    8.If the product stock quantity is zero, the application must display its availability status as "Out of Stock".
    9.Verify that updated product details are saved and displayed correctly.
    10.Verify that unauthorized users cannot update product details.
    11.Include validation scenarios for mandatory fields, invalid inputs, maximum and minimum field limits, and duplicate product details wherever applicable.
Format:
    Prepare the test case report using the IEEE 829-style test case template in a table format with the following columns:Test Case ID,Scenario,Title,Preconditions,Steps,Test Data,Expected Results,Actual Results,Environment (if required)
Example:
    T001 | Update product details by adding extra features | Update product details | Admin is logged in and Update button is active | Open application , Navigate to product , Click Edit , Add features , Click Update | Valid product details with description below 1000 words | Product details updated successfully | NOT EXECUTED
------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Give test data-Act as a QA tester. Generate 10 test cases for an email field:
5 valid and 5 invalid email addresses.
Include empty field, missing @, missing domain, and incorrect format.
Display as: Test Data | Valid/Invalid | Reason.


Find bugs in the text-Act as a software tester. Review the following login page requirements.
Identify missing requirements, unclear statements, and incorrect information.
Display as: Issue | Description | Suggested Correction.


Summarize the bug-Act as a QA analyst. Summarize the login failure bug in 2 sentences.
Mention the user impact first, followed by the current status.
Use simple English without technical terms.


Is the answer correct-Act as a reviewer. Compare the student's answer with the given question and reference answer.
Reply PASS if the answer is correct or FAIL if it is incorrect.
Give one sentence explaining the result.
------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Practical Activity
Task:Re-writing weak prompt
01-COLLEGE ADMISSION CHATBOT
Weak Prompt-Tell me about admission
Task:
    -Define roles
    -Provide College related information
    -Define the suitable output format
prompt:
Role:
Act as a college admission counsellor who helps students understand the admission process.

Context:
You are a chatbot for Sri Vasavi Engineering College, Tadepalligudem.

Task:
Explain the college admission process, eligibility criteria, available courses, fee details, required documents, and application procedure.

Instructions:
- Use simple English.
- Give clear and correct information.
- Explain step by step.
- If any information is not available, ask the student to contact the college.

Output Format:
1. Available Courses
2. Eligibility Criteria
3. Admission Process
4. Fee Details
5. Required Documents
6. Contact Information in bullet points format

02-CUSTOMER SUPPORT ASSISTANCE
Weak Prompt-Help the customer with their problem
Task:
    -Define customer support role.
    -Specify the company's product or service context
    -Define how to troubleshoot customer problems
    -Restrict unsupported solutions.
    -Define response structure and escalation rules.
Prompt:
Role:
Act as a customer support executive who helps customers solve their problems.

Context:
You provide customer support for an e-commerce company that sells products online.

Task:
Understand the customer's problem and guide them to solve it.

Instructions:
Ask the customer to explain their problem.
Identify the issue clearly.
Provide simple step-by-step troubleshooting instructions.
Do not provide solutions that are not related to the company's services.
Do not make promises about refunds or replacements without confirmation.
If the problem cannot be solved, escalate it to the support team.

Output Format:
1. Greeting
2. Problem Description
3. Possible Reason
4. Step-by-Step Solution
5. Final Confirmation
6. Escalation Details (if required)

Escalation Rules:
- If the issue is not resolved, transfer it to the technical support team.
- For payment and refund issues, contact the billing team.
- For delivery issues, contact the delivery support team.
-----------------------------------------------------------------------------------------------------------------------------------------------

