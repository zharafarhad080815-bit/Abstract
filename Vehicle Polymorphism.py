#Write a Python program to create two classes - BMW and Ferrari with similar methods and implement polymorphismPolymorphism on them.


from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

class BMW(Vehicle):
    def __init__(self, model):
        super().__init__("BMW", model)

    def start_engine(self):
        print(f"{self.brand} {self.model} engine started.")

    def stop_engine(self):
        print(f"{self.brand} {self.model} engine stopped.")

class Ferrari(Vehicle):
    def __init__(self, model):
        super().__init__("Ferrari", model)

    def start_engine(self):
        print(f"{self.brand} {self.model} engine started.")

    def stop_engine(self):
        print(f"{self.brand} {self.model} engine stopped.")

# Example usage
if __name__ == "__main__":
    bmw = BMW("X5")
    ferrari = Ferrari("F8")

    vehicles = [bmw, ferrari]

    for vehicle in vehicles:
        vehicle.start_engine()
        vehicle.stop_engine()
        print()