from abc import ABC, abstractmethod

class AppConfig:

    instance = None
    disabled:bool = True

    def __init__(self):

        if self.disabled is True:
            raise RuntimeError("You can not use a direct instance. Use AppConfig.getInstance() instead.")
        
        self.configs:list = {}

    @staticmethod
    def getInstance():
        if AppConfig.instance is None:
            AppConfig.disabled = False
            try:
                AppConfig.instance = AppConfig()
            finally:
                AppConfig.disabled = True

        return AppConfig.instance 

    def get(self, prop:str|None = None) -> str|dict:
        if prop is None:
            return self.configs
        return self.configs.get(prop) 
        
    def add(self, key: str, value: any ) -> None:
        self.configs[key] = value


# Test
config = AppConfig.getInstance()
config.add("name", "Kalva")
config.add("description", "Kalva is a software site")
print(config.get())
