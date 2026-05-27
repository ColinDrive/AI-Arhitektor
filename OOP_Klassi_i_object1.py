class PromptTemplate:
    def __init__(self, template):
        self.template = template

    def get_prompt(self, user_input):
        return self.template.format(user_input=user_input)
    
    def get_system_prompt(self):
        return "You are an expert AI assistant. Always be helpful and accurate."
    
    
template = PromptTemplate("You are a helpful AI assistant. User asked: {user_input}")
print(template.get_prompt("What is RAG?"))
print(template.get_prompt("How to build a RAG system?"))
print(template.get_system_prompt())
