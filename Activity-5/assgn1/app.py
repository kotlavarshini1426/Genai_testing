
test_cases = [
    {"id": "TC001", "question": "How can I return a product?", "expected_keyword": "return"},
    {"id": "TC002", "question": "When will my refund arrive?", "expected_keyword": "refund"},
    {"id": "TC003", "question": "How can I track my order?", "expected_keyword": "tracking"},
    {"id": "TC004", "question": "What is the delivery time?", "expected_keyword": "delivery"},
    {"id": "TC005", "question": "Can I cancel my order?", "expected_keyword": "cancel"},
    {"id": "TC006", "question": "What payment methods are available?", "expected_keyword": "payment"},
    {"id": "TC007", "question": "Is this product available?", "expected_keyword": "available"},
    {"id": "TC008", "question": "How can I report a damaged product?", "expected_keyword": "damaged"},
    {"id": "TC009", "question": "How do I change my delivery address?", "expected_keyword": "address"},
    {"id": "TC010", "question": "How can I contact customer support?", "expected_keyword": "support"}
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
passed = 0
failed = 0
for test in test_cases:
    test_id = test["id"]
    keyword = test["expected_keyword"]
    response = chatbot_responses[test_id]
    if keyword.lower() in response.lower():
        print(test_id, "- PASS")
        passed += 1
    else:
        print(test_id, "- FAIL")
        failed += 1
print("\nTotal Test Cases:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)
