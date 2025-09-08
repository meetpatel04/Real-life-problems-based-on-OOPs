# Design a system for a Parking Lot that handles cars and bikes. Each vehicle has a licence number. The lot has limited capacity.
class Vehicle:
    def __init__(self, licence_no):
        self.licence_no = licence_no
    
class Car(Vehicle):
    pass

class Bike(Vehicle):
    pass

class ParkingLot:
    def __init__(self, capacity):
        self.capacity = capacity
        self.parked = []

    def park(self, vehicle):
        if len(self.parked) < self.capacity:
            self.parked.append(vehicle)
            return f"parked {vehicle.__class__.__name__} - {vehicle.licence_no}"
        else:
            return "Parking Full"
    def leave(self, licence_no):
        for v in self.parked:
            if v.licence_no == licence_no:
                self.park.remove(v)
                return f"Vehicle {licence_no} left"
        return "Vehicle not found"
lot = ParkingLot(2)
print(lot.park(Car("CAR23")))
print(lot.park(Bike("BIKE7766")))
print(lot.park(Car("CAR5077")))
print(lot.leave(Car("CAR23")))