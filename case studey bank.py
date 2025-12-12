#class1
class Person:
    def __init__(self,name,id):
        self.name=name
        self.__id=id
    def set_id(self,id):
        self.__id=id
    def get_id(self):
        return self.__id
    def display_info(self):
        print(f"name is: {self.name}\n id: {self.get_id()}" )  
class Student(Person):
    def __init__(self, name, id,major,gpa):
        super().__init__(name, id)
        self.major=major
        self.__gpa=gpa
    def set_gpa(self,gpa):
        self.__gpa=gpa
    def get_gpa(self):
        return self.__gpa
    def display_info(self):
        print(f"major is : {self.major}\n gpa: {self.get_gpa()}")
        return super().display_info()
    def calculate_scholarship(self):
        gpa=self.get_gpa()
        if gpa>=3.8:
            print(f"the scholarship= 5000")
        elif gpa>=3.5:
            print(f"the scholarship= 3000")
        if gpa<3.5:
            print(f"the scholarship= 0")
class instractor(Person):
    def __init__(self, name, id,department,salary):
        super().__init__(name, id)
        self.department=department
        self.__salary=salary
    def set_salary(self,salary):
        self.__salary=salary
    def get_salary(self):
        return self.__salary
    def display_info(self):
        print(f"department is: {self.department}\n salary= {self.get_salary()}")
        return super().display_info()
    def calculate_bouns(self):
        hourswork=9
        extra=float(input("inter work hour:  "))
        if extra==hourswork:
            return f" your bonus= {self.get_salary() *0.1}"
        elif extra > hourswork:
           return f" your bonus= {(self.get_salary() *0.1) +(100*(extra-hourswork))}"
    
#class2
class Product:
    def __init__(self,name,price):
        self.name=name
        self.__price=float(price)
    def get_price(self):
        return self.__price
    def display_product(self):
        print(f"product name: {self.name}\n product price: {self.get_price()}")
class ElectronicProduct(Product):
    def __init__(self, name, price,warranty_years):
        super().__init__(name, price)
        self.warranty_years=warranty_years
    def display_product(self):
        print(f"warranty_years:{self.warranty_years}  ")
        return super().display_product()
    def calculate_discount(self):
        season=int(input("chosse season (1)for BlackFriday\n"
        "(2)for summer \n" \
        "(3)else"))
        if season==1 :
            discound=self.get_price()*0.2
            print(f"product {self.name} after deascound= {self.get_price()-discound}")
        elif season==2 :
            discound=self.get_price()*0.1
            print(f"product {self.name} after deascound= {self.get_price()-discound}")
        elif season==3 :
            discound=self.get_price()*0.05
            print(f"product {self.name} after deascound= {self.get_price()-discound}")
        else:
            print("enter right choice")
class ClothingProduct(Product):
        def __init__(self, name,price, size):
            super().__init__(name, price)
            self.size=size
        def display_product(self):
            print(f"product siza : {self.size}")
            return super().display_product()
        def calculate_discount(self):
            discount=0.15
            discount=self.get_price()*0.15
            print(f"product {self.name} after deascound= {self.get_price()-discount}")
        

#class 3
from abc import ABC , abstractmethod
class Vehicle(ABC):
    def __init__(self,model):
        self.model=model
    @abstractmethod
    def calculate_maintenance_cost(self):
        pass
    def display_info(self):
        print(f"vihicle model : {self.model}")
class car(Vehicle):
    def __init__(self, model,fuel_type,mileage):
        super().__init__(model)
        self.fuel_type=fuel_type
        self.__mileage=mileage
    def get_mileage(self):
        return self.__mileage
    def calculate_maintenance_cost(self):
        mileage=self.get_mileage()
        Fuel_type=int(input("enter (1) for petrol ,(2) for diesel"))
        if Fuel_type==1:
          print(f" maintenance_cost= {mileage*0.5}")
        if Fuel_type==2:
          print(f" maintenance_cost= {mileage*0.3}")
        else:
            print("enter 1 or 2")
    def display_info(self):
        print(f"mileage: {self.get_mileage()} , fuel_type : {self.fuel_type}")
        return super().display_info()
class Truck(Vehicle):
    def __init__(self, model,load_capacity):
        super().__init__(model)
        self.load_capacity=load_capacity
    def calculate_maintenance_cost(self):
        cost= 2.0* self.load_capacity
        print(cost)
    def display_info(self):
        print(f"load_capacity: {self.load_capacity}")
        return super().display_info()

    
