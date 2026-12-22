#import required modules
import json 
#create data
test_cases=[{

    "id":"TC_001",
    "title":"Verify login successful with valid credentials",
    "precondition":"User should be registered",
    "steps":["open the application","Enter valid username and password","Click on login button"],
    "expected_result":"User should be logged in successfully",
},
{
    
    "id":"TC_002",
    "title":"Verify login unsuccessful with invalid credentials",
    "precondition":"User should be registered",
    "steps":["open the application","Enter invalid username and password","Click on login button"],
    "expected_result":"User should not be logged in and error message should be displayed",
},
{
        
    "id":"TC_003",
    "title":"Verify password reset functionality",
    "precondition":"User should be registered",
    "steps":["open the application","Click on forgot password link","Enter registered email address","Click on reset password button"],
    "expected_result":"User should receive a password reset email",
}
]
#store data in json file
with open("test_cases.json","w") as f:
    json.dump(test_cases,f,indent=4)
print("data saved")
# #load the data from the file
with open("test_cases.json","r") as f:
    loaded_data=json.load(f)
for test_case in loaded_data:
    print("ID:", test_case["id"])
    print("Title:", test_case["title"])
print("ID:", loaded_data[0]["id"])
print("Title:", loaded_data[0]["title"])