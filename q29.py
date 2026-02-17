from abc import ABC, abstractmethod

class Media(ABC):
    @abstractmethod
    def play(self):
        pass


class MP3(Media):
    def play(self):
        print("Playing MP3 file")


class MP4(Media):
    def play(self):
        print("Playing MP4 file")


media = input("Enter media type (mp3/mp4): ").lower()

if media == "mp3":
    m = MP3()
elif media == "mp4":
    m = MP4()
else:
    print("Invalid media format")
    exit()

m.play()
