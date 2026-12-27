test_cases = [
    {
        "test_id": "TC001",
        "prompt": "Suggest five tourist places in Goa",
        "required_keywords": ["Goa"],
        "min_length": 50,
        "expected_format": "text"
    },
    {
        "test_id": "TC002",
        "prompt": "Give a 3-day travel plan",
        "required_keywords": ["day"],
        "min_length": 50,
        "expected_format": "text"
    },
    {
        "test_id": "TC003",
        "prompt": "Suggest budget hotels in Goa",
        "required_keywords": ["hotel"],
        "min_length": 40,
        "expected_format": "text"
    },
    {
        "test_id": "TC004",
        "prompt": "Best time to visit Manali",
        "required_keywords": ["Manali"],
        "min_length": 40,
        "expected_format": "text"
    },
    {
        "test_id": "TC005",
        "prompt": "Suggest beaches in Goa",
        "required_keywords": ["beach"],
        "min_length": 40,
        "expected_format": "text"
    },
    {
        "test_id": "TC006",
        "prompt": "Suggest adventure activities",
        "required_keywords": ["adventure"],
        "min_length": 40,
        "expected_format": "text"
    },
    {
        "test_id": "TC007",
        "prompt": "Suggest places to visit in Kerala",
        "required_keywords": ["Kerala"],
        "min_length": 40,
        "expected_format": "text"
    },
    {
        "test_id": "TC008",
        "prompt": "Suggest famous foods in Goa",
        "required_keywords": ["food"],
        "min_length": 40,
        "expected_format": "text"
    },
    {
        "test_id": "TC009",
        "prompt": "Suggest a travel budget",
        "required_keywords": ["budget"],
        "min_length": 40,
        "expected_format": "text"
    },
    {
        "test_id": "TC010",
        "prompt": "Suggest tourist places in Hyderabad",
        "required_keywords": ["Hyderabad"],
        "min_length": 40,
        "expected_format": "text"
    }
]
chatbot_responses = {
    "TC001": "Goa has many tourist places like Baga Beach, Fort Aguada and Dudhsagar Falls.",
    "TC002": "Day 1: Visit beaches. Day 2: Explore forts. Day 3: Enjoy local markets and shopping.",
    "TC003": "Goa has many budget hotels offering comfortable rooms at affordable prices.",
    "TC004": "Manali is best visited during summer and winter for beautiful mountain views.",
    "TC005": "Goa has beautiful beaches like Baga Beach, Calangute Beach and Anjuna Beach.",
    "TC006": "Adventure activities include trekking, rafting, camping and paragliding.",
    "TC007": "Kerala has beautiful places like Munnar, Alleppey and Wayanad.",
    "TC008": "Goa food includes fish curry, rice, seafood and traditional local dishes.",
    "TC009": "A travel budget should include transport, food, accommodation and sightseeing costs.",
    "TC010": "Hyderabad has tourist places like Charminar, Golconda Fort and Hussain Sagar."
}
def check_keywords(response, keywords):
    for keyword in keywords:
        if keyword.lower() not in response.lower():
            return "FAIL"
    return "PASS"
def check_length(response, min_length):
    if len(response) >= min_length:
        return "PASS"

    return "FAIL"
def check_empty(response):
    if response.strip() != "":
        return "PASS"
    return "FAIL"
def check_format(response, expected_format):
    if expected_format == "text" and isinstance(response, str):
        return "PASS"
    elif expected_format == "list" and isinstance(response, list):
        return "PASS"
    else:
        return "FAIL"
def evaluate_response(test, response):
    keyword_result = check_keywords(
        response, test["required_keywords"]
    )
    length_result = check_length(
        response, test["min_length"]
    )
    empty_result = check_empty(response)
    format_result = check_format(
        response, test["expected_format"]
    )
    print("\n", test["test_id"])
    print("Keyword Validation:", keyword_result)
    print("Length Validation:", length_result)
    print("Empty Response Check:", empty_result)
    print("Format Validation:", format_result)
    if (keyword_result == "PASS" and length_result == "PASS" and empty_result == "PASS" and format_result == "PASS"):
        print("Final Status: PASS")
        return "PASS"
    else:
        print("Final Status: FAIL")
        return "FAIL"
passed = 0
failed = 0
for test in test_cases:
    response = chatbot_responses[test["test_id"]]
    result = evaluate_response(test, response)

    if result == "PASS":
        passed =passed+1
    else:
        failed =failed+1
print("\nTotal Tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)
