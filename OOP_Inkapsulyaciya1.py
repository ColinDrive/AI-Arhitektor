class UserAccount:
    def __init__(self, username, email):
        self.__username = username
        self.__email = email

    @property
    def username(self):
        return self.__username
    
    @username.setter
    def username(self, new_username):
        if isinstance(new_username, str) and len(new_username.strip()) > 0:
            self.__username = new_username.strip()
        else:
            print("Warning! Username must be a non-empty string!")
    
    @property
    def email(self):
        return self.__email
    
    @email.setter
    def email(self, new_email):
        if (isinstance(new_email, str) and
            "@" in new_email and
            "." in new_email.split("@")[-1]):
            self.__email = new_email.strip()
        else:
            print("Warning! Invalid email format!")


    def display_info(self):
        return f"Username: {self.username}\tEmail: {self.email}"
    
user = UserAccount("alex_dev", "alex@example.com")
print(user.username)
print(user.email)
print(user.display_info())

user.username = "  "
user.username = 123
user.username = "   Alex   "
user.email = "alexexample.com"
user.email = "alex@examplecom"

print(user.display_info())
