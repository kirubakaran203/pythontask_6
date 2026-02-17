from abc import ABC, abstractmethod

class Processor(ABC):
    @abstractmethod
    def process(self):
        pass


class ImageProcessor(Processor):
    def process(self):
        print("Processing image data")


class TextProcessor(Processor):
    def process(self):
        print("Processing text data")


ptype = input("Enter processor type (image/text): ").lower()

if ptype == "image":
    p = ImageProcessor()
elif ptype == "text":
    p = TextProcessor()
else:
    print("Invalid processor")
    exit()

p.process()
