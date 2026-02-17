from abc import ABC, abstractmethod

class Shipment(ABC):
    @abstractmethod
    def delivery_time(self):
        pass


class AirShipment(Shipment):
    def delivery_time(self):
        return "2 Days"


class GroundShipment(Shipment):
    def delivery_time(self):
        return "7 Days"


ship = input("Enter shipment type (air/ground): ").lower()

if ship == "air":
    s = AirShipment()
elif ship == "ground":
    s = GroundShipment()
else:
    print("Invalid shipment type")
    exit()

print("Estimated Delivery Time:", s.delivery_time())
