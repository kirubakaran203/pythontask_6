from abc import ABC, abstractmethod

class Plugin(ABC):
    @abstractmethod
    def execute(self):
        pass


class AuthPlugin(Plugin):
    def execute(self):
        print("Authentication plugin executed")


class LogPlugin(Plugin):
    def execute(self):
        print("Logging plugin executed")


plugin = input("Enter plugin (auth/log): ").lower()

if plugin == "auth":
    p = AuthPlugin()
elif plugin == "log":
    p = LogPlugin()
else:
    print("Invalid plugin")
    exit()

p.execute()
