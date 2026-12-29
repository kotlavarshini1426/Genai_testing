class ChatTest:
    def __init__(self,test_id,question,expected_keyword,actual_answer):
        self.test_id=test_id
        self.question=question
        self.expected_keyword=expected_keyword
        self.actual_answer=actual_answer
    def run(self):
        if self.expected_keyword in self.actual_answer.lower():
            return "PASS"
        else:
            return "FAIL"
    def report(self):
        print(f"{self.test_id} | {self.run()}")
tc1=ChatTest("GT01","What is Python?","programming","Python is a programming language")
tc2=ChatTest("GT02","What is RAG?","retrieval","RAG uses document search")
tc3=ChatTest("GT03","What is Java?","object-oriented","Java is an object-oriented language")
tc4=ChatTest("GT04","What is AI?","intelligence","AI simulates human intelligence")
tc5=ChatTest("GT05","What is SQL?","database","SQL is used for database operations")
test_case=[tc1,tc2,tc3,tc4,tc5]
p=0
f=0
for tc in test_case:
    tc.run()
    if tc.run()=="PASS":
        p+=1
    else:
        f+=1

    tc.report()
print("Total:",len(test_case))
print("PASS:",p)
print("FAIL:",f)
