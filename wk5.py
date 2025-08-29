# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Child Class inheriting from Device
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # inherit brand & model
        self.storage = storage
        self.battery = battery

    def call(self, number):
        print(f"Calling {number}... 📞")

    def charge(self):
        print(f"{self.device_info()} is charging... 🔋")

    def phone_info(self):
        return f"{self.device_info()} | {self.storage}GB | {self.battery}mAh"

# Creating objects
phone1 = Smartphone("Samsung", "S23", 256, 5000)
phone2 = Smartphone("iPhone", "14 Pro", 128, 4200)

print(phone1.phone_info())
phone1.call("0712345678")
phone1.charge()

print(phone2.phone_info())
class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

class Boat:
    def move(self):
        print("Sailing 🚤")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

class Boat:
    def move(self):
        print("Sailing 🚤")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

class Boat:
    def move(self):
        print("Sailing 🚤")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
