def test_division():
    try:
        result=10/0
    except ZeroDivisionError:
        print("Test Passed:Division by Zero")
    else:
        print("Test Filed:Exception not generated")
    finally:
        print("Test execution completed!")
test_division()