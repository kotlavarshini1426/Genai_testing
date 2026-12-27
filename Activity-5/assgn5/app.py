import json
test_cases = [
    {"test_id": "TC001", "expected_keyword": "return"},
    {"test_id": "TC002", "expected_keyword": "refund"},
    {"test_id": "TC003", "expected_keyword": "tracking"},
    {"test_id": "TC004", "expected_keyword": "delivery"},
    {"test_id": "TC005", "expected_keyword": "cancel"},
    {"test_id": "TC006", "expected_keyword": "payment"},
    {"test_id": "TC007", "expected_keyword": "available"},
    {"test_id": "TC008", "expected_keyword": "damaged"},
    {"test_id": "TC009", "expected_keyword": "address"},
    {"test_id": "TC010", "expected_keyword": "support"},
    {"test_id": "TC011", "expected_keyword": "confirmation"},
    {"test_id": "TC012", "expected_keyword": "discount"},
    {"test_id": "TC013", "expected_keyword": "exchange"},
    {"test_id": "TC014", "expected_keyword": "invoice"},
    {"test_id": "TC015", "expected_keyword": "orders"},
    {"test_id": "TC016", "expected_keyword": "shipping"},
    {"test_id": "TC017", "expected_keyword": "warranty"},
    {"test_id": "TC018", "expected_keyword": "replacement"},
    {"test_id": "TC019", "expected_keyword": "offer"},
    {"test_id": "TC020", "expected_keyword": "help"}
]
chatbot_responses = {
    "TC001": "You can return the product.",
    "TC002": "Your refund will arrive soon.",
    "TC003": "Track your order using tracking.",
    "TC004": "Your delivery takes 5 days.",
    "TC005": "You can cancel your order.",
    "TC006": "We accept online payment.",
    "TC007": "The product is available.",
    "TC008": "Report the damaged product.",
    "TC009": "Change your delivery address.",
    "TC010": "Contact customer support.",
    "TC011": "You will receive confirmation.",
    "TC012": "We provide discount offers.",
    "TC013": "You can exchange the product.",
    "TC014": "Download your invoice.",
    "TC015": "View your previous orders.",
    "TC016": "Your order will be shipped soon.",
    "TC017": "This product comes with warranty.",
    "TC018": "We provide replacement services.",
    "TC019": "Special offers are available.",
    "TC020": "How can I help you?"
}
def validate_response(test):
    test_id = test["test_id"]
    keyword = test["expected_keyword"]
    response = chatbot_responses[test_id]
    if not isinstance(response, str):
        raise TypeError("Invalid response type")
    if response == "":
        raise ValueError("Empty response")
    if keyword.lower() in response.lower():
        return "PASS"
    else:
        return "FAIL"
passed = 0
failed = 0
errors = 0
error_details = []
for test in test_cases:
    try:
        result = validate_response(test)
        print(test["test_id"], "-", result)
        if result == "PASS":
            passed += 1
        else:
            failed += 1
    except KeyError as e:
        errors += 1
        error_details.append({
            "test_id": test.get("test_id", "Unknown"),
            "error": "Missing field " + str(e)
        })
        print(test.get("test_id", "Unknown"),
              "- ERROR: Missing field", e)
    except TypeError as e:
        errors += 1
        error_details.append({
            "test_id": test.get("test_id", "Unknown"),
            "error": str(e)
        })
        print(test.get("test_id", "Unknown"), "- ERROR:", e)
    except Exception as e:
        errors += 1
        error_details.append({
            "test_id": test.get("test_id", "Unknown"),
            "error": str(e)
        })
        print(test.get("test_id", "Unknown"), "- ERROR:", e)
with open("errors.json", "w") as file:
    json.dump(error_details, file, indent=4)
print("\nExecution Completed")
print("\nTotal:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)
print("Errors:", errors)
print("\nError details saved to errors.json")
