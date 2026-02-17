from abc import ABC, abstractmethod

class Plugin(ABC):
    @abstractmethod
    def run(self):
        pass


class AudioPlugin(Plugin):
    def run(self):
        print("Audio plugin running")


class VideoPlugin(Plugin):
    def run(self):
        print("Video plugin running")


choice = input("Enter plugin (audio/video): ").lower()

if choice == "audio":
    p = AudioPlugin()
elif choice == "video":
    p = VideoPlugin()
else:
    print("Invalid plugin")
    exit()

p.run()
