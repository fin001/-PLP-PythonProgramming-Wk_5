
class Bike:
    def move(self):
        return "Riding!"

class Car:
    def move(self):
        return "Driving!"

class Airplane:
    def move(self):
        return "Flying!"

class Yacht:
    def move(self):
        return "Sailing!"

for vehicle in [Bike(), Car(), Airplane(), Yacht()]:
    print(vehicle.move())

