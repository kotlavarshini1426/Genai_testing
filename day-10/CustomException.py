#Scenario:
#Marks should be between 0 to 100
#Negative marks are invalid.
#Marks are greater than 100 are invalid

#1.create your own class of exception
#2.Inherit Parent Class-Exception

class InvalidMarkError(Exception):
    pass

def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarkError("Marks should be between 1 to 100")

try:
    validate_marks(120)
except  InvalidMarkError as e:
    print("Message:",e)
else:
    print("Valid Marks")
