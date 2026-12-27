
test_cases = [
    {"id": "TC001","expected_keyword": "return"},
    {"id": "TC002","expected_keyword": "refund"},
    {"id": "TC003","expected_keyword": "tracking"},
    {"id": "TC004","expected_keyword": "delivery"},
    {"id": "TC005","expected_keyword": "cancel"},
    {"id": "TC006","expected_keyword": "payment"},
    {"id": "TC007","expected_keyword": "available"},
    {"id": "TC008","expected_keyword": "damaged"},
    {"id": "TC009","expected_keyword": "address"},
    {"id": "TC010","expected_keyword": "support"}
]
chatbot_responses = {
    "TC001": "You can return a product within 7 days.",
    "TC002": "Your refund will be processed within 5 days.",
    "TC003": "Use the tracking option to track your order.",
    "TC004": "Your delivery will take 3 to 5 days.",
    "TC005": "You can cancel your order before shipping.",
    "TC006": "We accept multiple payment methods.",
    "TC007": "This product is currently available.",
    "TC008": "You can report a damaged product to our team.",
    "TC009": "You can update your delivery address in your account.",
    "TC010": "Contact our customer support team for assistance."
}
def execute_test_case(test_id, actual_response, expected_keyword):
    if expected_keyword.lower() in actual_response.lower():
       return "PASS"
    else:
        return "FAIL"
def execute_all_tests():
    passed = 0
    failed = 0
    for test in test_cases:
        test_id = test["id"]
        keyword = test["expected_keyword"]
        response = chatbot_responses[test_id]
        result = execute_test_case(test_id, response, keyword)
        print(test_id, "-", result)
        if result == "PASS":
            passed += 1
        else:
            failed += 1
    total = len(test_cases)
    percentage = (passed / total) * 100
    print("\nTotal Tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    print("Pass Percentage:", round(percentage, 2), "%")
execute_all_tests()
