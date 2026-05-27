class SimpleLLM:
    def __init__(self, model_name):
        self.model_name = model_name

    def generate(self, prompt):
        return f"[{self.model_name}]  Otvet: {prompt} (simulyaciya)"
    
    
gpt = SimpleLLM("gpt-4")
print(gpt.generate("What is simulation?"))