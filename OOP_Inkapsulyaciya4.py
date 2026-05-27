class ApiClient:
    def __init__(self, api_key):
        self.__api_key = api_key

    @property
    def api_key(self):
        return self.__api_key
    
    def make_request(self, endpoint):
        return f"Request to {endpoint} with key: {self.api_key[:9]}...[hidden]"
    

    def change_key(self, new_key):
        if len(new_key) > 15:
            self.__api_key = new_key
            return "Key changed successfully"
        else:
            return "Warning! New key must be longer than 15 characters!"





client = ApiClient("sk-1234567890abcdef12345")

print(client.make_request("generate_text"))
print(client.change_key("shortkey"))

print(client.change_key("sk-newsuperlongkey123456789"))
print(client.make_request("analyze_image"))