class TestCase:
    def __init__(self,test_id,test_name,expected_result,actual_result): #self used to create instance variables
        self.test_id=test_id
        self.test_name=test_name
        self.expected_result=expected_result
        self.actual_result=actual_result
    def report(self):
        print(f"{self.test_id}|{self.test_name}|{self.run()}")
       
    def run(self):
        if self.expected_result.lower() == self.actual_result.lower():
            return "PASS"
        else:
            return "FAIL"
tc1=TestCase("TC01","Valid registration","Success","Success")
tc2=TestCase("TC02","Invalid email","Error","Error")
tc3=TestCase("TC03","Empty username","Error","Success")
tc4=TestCase("TC04","Duplicate email","Error","Error")
tc5=TestCase("TC05","Valid password","Success","Success")
list=[tc1,tc2,tc3,tc4,tc5]
p=0
f=0
for tc in list:
    tc.run()
    if tc.run()=="PASS":
        p=p+1
    else: 
        f=f+1
    tc.report()
print(len(list))
print("Pass:",p)
print("Failed:",f)
