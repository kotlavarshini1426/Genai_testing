class APITest:
    def __init__(self,test_id,endpoint,expected_status,actual_status): #self used to create instance variables
        self.test_id=test_id
        self.endpoint=endpoint
        self.expected_status=expected_status
        self.actual_status=actual_status
    def run(self):
            if self.expected_status == self.actual_status:
                return "PASS"
            else:
                return "FAIL"
    def report(self):
        print(f"{self.test_id}|{self.endpoint}|{self.run()}|Successful:{self.is_successful()}")
    def is_successful(self):
            if self.actual_status >= 200 and self.actual_status <=299:
                return "TRUE"
            else:
                return "FALSE"   
tc1=APITest("API01","/students",200,200)
tc2=APITest("API02","/students/10",200,404)
tc3=APITest("API03","/login",401,401)
tc4=APITest("API04","/register",201,201)
list=[tc1,tc2,tc3,tc4]
p=0
f=0
for tc in list:
    tc.report()
