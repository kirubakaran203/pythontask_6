from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass


class Email(Notification):
    def send(self, message):
        print("Email sent:", message)


class SMS(Notification):
    def send(self, message):
        print("SMS sent:", message)


notif_type = input("Enter notification type (email/sms): ").lower()
msg = input("Enter message: ")

if notif_type == "email":
    n = Email()
elif notif_type == "sms":
    n = SMS()
else:
    print("Invalid notification type")
    exit()

n.send(msg)
