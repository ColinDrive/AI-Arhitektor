class ChatSession():
    def __init__(self, user_name):
        self.user_name = user_name
        self.history = []

    def add_message(self, message):
        self.history.append(message)
        return f"Message give: {message}"
    
    def get_history(self):
        return "\n".join(self.history)
    
session = ChatSession("Alex")
print(session.add_message("Hello, how do you do?"))
print(session.add_message("Say for RAG"))
print(session.get_history())
