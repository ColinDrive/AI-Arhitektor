class MemoryManager:
    def __init__(self, user_id):
        self.user_id = user_id
        self.memory = {}

    def save(self, key, value):
        self.memory[key] = value
        return f"Saved {key}: {value}"
    
    def get(self, key):
        if key in self.memory:
            return self.memory[key]
        else:
            return f"No data for {key}"
    
memory = MemoryManager("user_123")
print(memory.save("last_topic", "RAG"))
print(memory.save("preferred_model", "gpt-4"))
print(memory.get("last_topic"))
print(memory.get("unknown_key"))