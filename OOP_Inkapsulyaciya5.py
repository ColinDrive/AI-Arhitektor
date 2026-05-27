class ConfigManager:
    def __init__(self, config_name):
        self.__config_name = config_name
        self.__settings = {}

    @property
    def config_name(self):
        return self.__config_name
    
    def set_setting(self, key, value):
        self.__settings[key] = value
        return f"Setting '{key}' saved with value: {value}"
        
    def get_setting(self, key):
        if key in self.__settings:
            return self.__settings[key]
        else:
            return f"No such setting: {key}"
        
    def show_all_settings(self):
        if not self.__settings:  # Если словарь пустой — возвращаем сообщение
            return "No settings saved yet."
        
        result = []
        for key, value in self.__settings.items(): # Проходим по словарю с помощью .items() (получаем и ключ, и значение).
            result.append(f"{key}: {value}") # Собираем строки в список.
        
        return "\n".join(result) # Соединяем их через перенос строки.
    
config = ConfigManager("AI Project Config")

print(config.set_setting("temperature", 0.7))
print(config.set_setting("max_tokens", 2000))
print(config.get_setting("temperature"))
print(config.get_setting("unknow"))
print(config.show_all_settings())