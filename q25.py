from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def upload(self, file_name):
        pass


class AWS(Storage):
    def upload(self, file_name):
        print(f"{file_name} uploaded to AWS")


class GCP(Storage):
    def upload(self, file_name):
        print(f"{file_name} uploaded to GCP")


provider = input("Enter storage provider (aws/gcp): ").lower()
file = input("Enter file name: ")

if provider == "aws":
    s = AWS()
elif provider == "gcp":
    s = GCP()
else:
    print("Invalid provider")
    exit()

s.upload(file)
