def prepare_prompt(user_text):
    if user_text == "":
        return "Error: Prompt is empty"
    else:
        return f"Ready prompt: {user_text}"
    
print(prepare_prompt(""))
print(prepare_prompt("Hellow"))