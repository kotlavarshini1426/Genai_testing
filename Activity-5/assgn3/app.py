import json
chatbot_responses={
    "TC001":"you can return the damaged product within 7 days",
    "TC002":"you will receive your refund within 2 weeks",
    "TC003":"you can track your order by using order ID",
    "TC004":"it takes 5 days to deliver",
    "TC005":"you can cancel your order before shipping",
    "TC006":"we have 2 payment methods they are through online or COD",
    "TC007":"The product is currently available",
    "TC008":"you can raise a complaint about the damaged product",
    "TC009":"yes,you can change the delivery address",
    "TC010":"Contact customer support for assistance",
    "TC011":"You will receive an order confirmation",
    "TC012":"We provide special discount offers",
    "TC013":"You can exchange the product within 7 days",
    "TC014":"Download your invoice from your account",
    "TC015":"You can view your previous orders"
}
try:
    with open("test_cases.json","r") as file:
        test_cases=json.load(file)
    print("Test cases loaded successfully:",len(test_cases))
    passed=0
    failed=0
    for test in test_cases:
        test_id=test["test_id"]
        keyword=test["expected_keyword"]
        response=chatbot_responses[test_id]
        if keyword.lower() in response.lower():
            test["status"]="PASS"
            passed=passed+1
        else:
            test["status"]="FAIL"
            failed=failed+1
    with open("test_results.json","w") as file:
        json.dump(test_cases,file,indent=4)
    print("Test execution completed.")
    print("\nResults saved to test_results.json")
    print("\nTotal Tests:", len(test_cases))
    print("Passed:", passed)
    print("Failed:", failed)

except FileNotFoundError:
    print("Error: JSON file not found.")

except json.JSONDecodeError:
    print("Error: Invalid JSON format.")

except KeyError as e:
    print("Error: Missing field", e)
