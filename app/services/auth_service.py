def login_user(email: str, password: str):
     if email != "admin@office.com" or password != "123456":
          raise ValueError("Invalid credentials")

     return "fake-jwt-token"