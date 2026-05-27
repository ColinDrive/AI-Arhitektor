def validate_api_key(key):
    if key == "" or key == " ":
        return "Error: API key is missing"
    else:
        return "API key is valid"
    
print(validate_api_key(""))
print(validate_api_key(" "))
print(validate_api_key("Hello"))
