class Conversation:
    def __init__(self, user_name):
        self.user_name = user_name
        self.history = []

    def add_user_message(self, text):
        self.history.append(text)
        return f"User: {text}"
    
    def add_assistant_message(self, text):
        self.history.append(text)
        return f"Assistant: {text}"
    
    def get_full_history(self):
        return "\n".join(self.history)
    
chat = Conversation("Alex")
print(chat.add_user_message("Hello"))
print(chat.add_assistant_message("Hi! What can help?"))
print(chat.get_full_history())