from abc import ABC, abstractmethod
# from numpy import nanargmax
# a=3
print(type(ABC))

#An object is created by a Class
#A class is created by  Metaclass

# print(type(nanargmax))
'''abc is abstract base class  '''
# print(dir(abstractmethod))

#Exceptin
class FuelError(Exception):
    pass

#Composition
class Engine:
    def __init__(self,horsepower,fuel_type):
        self.horsepower=horsepower
        self.fuel_type=fuel_type
    def start(self):
        return f"Engine Started with {self.horsepower} HP using {self.fuel_type} fuel."
    
#Abstraction->Never create object of abstract class, or u will get an error.
class Automobile(ABC): #This is the abstract class
    vehicle_count=0 #Class level variable
    
    def __init__(self,brand,model,price):
        self._brand=brand #Encapsulation - Protected
        self._model=model
        self._price=price
        Automobile.vehicle_count+=1
    @abstractmethod
    def mileage(self):
        pass
    @abstractmethod
    def vehicle_type(self):
        pass
    def get_details(self):
        return f"{self._brand} {self._model} - Rs.{self._price}"
    #use classmethod work with vehicle count
    @classmethod
    def total_vehicle(cls):
        return cls.vehicle_count
    @staticmethod
    def company_policy():
        return "All vehicles have 3 years warranty"

#Inheritance:- Using abstract class in derived classes.

class Car(Automobile):
    def __init__(self, brand, model, price, engine, fuel_capacity):
        super().__init__(brand, model, price)
        self.engine=engine #HAS-A Relationship
        self.fuel_capacity = fuel_capacity  # FIX: fuel_capacity was missing
    def mileage(self):#Concrete class mein abstract methods ko daalon jaise maine daala
        return "15km/litre"
    def vehicle_type(self):#Same here-> abstract class ke implementation
        return "Car"
    def refuel(self, liters):
        # self.liters=liters
        '''We do not go ahead with this approach since self.liters create an object instance which we can access thru different methods and we do not want to access it somewhere else. We want to use it temporarily.'''
        if liters<=0:
            raise FuelError("Invalid Fuel amount")
        self.fuel_capacity+=liters
        return f"Refueled {liters} liters"

class ElectricCar(Car):
    def mileage(self): #polymorphism override
        return "120 km/charge"
    def vehicle_type(self):
        return "ElectricCar"

#Operator Overloading:-
class Showroom:
    def __init__(self,name):
        self.name=name
        self.cars=[]
    def add_car(self,car):
        self.cars.append(car)
    def __add__(self,other):
        new_showroom=Showroom(self.name+" & "+other.name)  # FIX: other.name
        return new_showroom
    def display(self):
        return [car.get_details() for car in self.cars]
    
    #Polymorphism Function
    @staticmethod  # FIX: missing decorator
    def print_vehicle_info(vehicle):
        print(vehicle.get_details())
        print("Type:",vehicle.vehicle_type())
        print("Mileage:",vehicle.mileage())

#brand, model, price, engine, fuel_capacity

#Main Program
if __name__=="__main__":
    try:
        engine1=Engine(120,"Petrol")
        engine2=Engine(150,"Electric")

        car1=Car("Toyota","Corolia",1500000,engine1,40)
        car2=ElectricCar("Tesla","Model 3",4500000,engine2,0)

        print(engine1.start())
        print(engine2.start())

        showroom1=Showroom("City Motors")
        showroom2=Showroom("Pashankar Motors")

        showroom1.print_vehicle_info(car1)
        showroom1.print_vehicle_info(car2)

        showroom1.add_car(car1)  # FIX: method name
        showroom1.add_car(car2)  # FIX: method name

        mega_showroom=showroom1+showroom2

        for car in mega_showroom.display():
            print(car)
        
        print("Total Vehicle: ",Automobile.total_vehicle())
        print("Policy: ",Automobile.company_policy())

        print(car1.refuel(10))
    except FuelError as e:
        print("Fuel Error:",e)


        
    

# A=Automobile()
# print(A)

#Abstract class never makes object. for making objects u need concrete class