class Bug:
    def __init__(self,bug_id,summary,severity):
        self.bug_id=bug_id
        self.summary=summary
        self.severity=severity
        self.status="Open"
    def display(self):
        print(f"{self.bug_id}|{self.summary}|{self.severity}|{self.status}")
    def close(self):
        self.status="Close"
Bug1=Bug("BUG101","Login button not working","High")
Bug2=Bug("BUG102","Incorrect page title","Low")
Bug3=Bug("BUG103","Paymeuuuuuunt failure","Critical")
list=[Bug1,Bug2,Bug3]
for bug in list:
    bug.display()
Bug2.close()
print("\n After closing BUG102:")
Bug2.display()