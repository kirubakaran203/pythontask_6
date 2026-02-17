from abc import ABC, abstractmethod

class Response(ABC):
    @abstractmethod
    def reply(self):
        pass


class Friendly(Response):
    def reply(self):
        print("Hey! How can I help you? 😊")


class Formal(Response):
    def reply(self):
        print("Hello. How may I assist you?")


style = input("Choose response style (friendly/formal): ").lower()

if style == "friendly":
    r = Friendly()
elif style == "formal":
    r = Formal()
else:
    print("Invalid style")
    exit()

r.reply()
