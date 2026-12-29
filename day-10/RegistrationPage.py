class InvalidCredentials(Exception):
  pass


class EmptyUsername(Exception):
  pass


class EmailCheck(Exception):
  pass

class PhnNo(Exception):
  pass





def validate_login(username, password):
  if not username:
    raise EmptyUsername("username cannot be empty")
  if not password:
    raise EmptyPassword("password cannot be empty")

  if username != "admin" or password != "admin@123":
    raise InvalidCredentials("invalid credentials")


username = input("Enter username: ")
password = input("Enter password: ")

try:
  validate_login(username, password)
except EmptyUsername as e:
  print("Message:", e)
except EmptyPassword as e:
  print("Message:", e)
except InvalidCredentials as e:
  print("Message:", e)

else:
  print("Login successful")
