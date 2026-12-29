#Exception handling Mechanism:try,except,finally keyword
#In-build Exception classes
#Exception,ValueError,TypeError,ZeroDivisionError,KeyError,FileNotFoundError
try:
    a=int(input("Enter number 1:"))
    b=int(input("Enter number 2:"))
    c=a/b
except ValueError as e:
    print("Message:",e)
except ZeroDivisionError as e:
    print("Message:",e)
else:
    print("Result:",c)
#sample data
#tc1:10,20,tc2:10,twenty,tc3:20,0

