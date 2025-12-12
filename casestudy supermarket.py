#class 
import sys
import random
class Product:
    _supermarket_name="Carrefour"
    def __init__(self,product_id,product_name,product_price,manufacturer,weight,expiration_date,Year_of_manufacture):
        self.__product_id=product_id
        self.product_name=product_name
        self.product_price=product_price
        self.manufacturer=manufacturer
        self.weight=weight
        self.expiration_date=expiration_date
        self.Year_of_manufacture=Year_of_manufacture
    
    def set_product_id(self,product_id):
        self.__product_id=product_id
    
    def get_product_id(self):
        return self.__product_id
    def print_details(self):
        print(f"Super Market Name : {Product._supermarket_name}")
        print(f" Product Name is : {self.product_name}")
        print(f"Product Price : {self.product_price}")
        print(f"manufacturer: {self.manufacturer}")
        print(f"Product weight: {self.weight}")
        print(f"expiration_date: {self.expiration_date}")
        print(f"Year_of_manufacture : {self.Year_of_manufacture}")

class Healthy(Product):
    def __init__(self, product_id, product_name, product_price, manufacturer, weight, expiration_date, Year_of_manufacture,components,calories=0.0):
        super().__init__(product_id, product_name, product_price, manufacturer, weight, expiration_date, Year_of_manufacture)
        
        self.components=components
        self.calories=calories
    def print_details(self):
        print(f"Product calories: {self.calories}")
        print(f"Product components : {self.components}")
        super().print_details()

class CaloriesComponents(Healthy):
    def __init__(self, product_id, product_name, product_price, manufacturer, weight, expiration_date, Year_of_manufacture, components, calories=0):
        super().__init__(product_id, product_name, product_price, manufacturer, weight, expiration_date, Year_of_manufacture, components, calories)
        self.products = []
        self.healthy_products = []
    def add_new_product(self):
         product_id = input("Product ID: ")
         name= input("Product Name: ")
         price = float(input("Product Price: "))
         manufacturer = input("Manufacturer: ")
         weight = float(input("Weight: "))
         expiration_date = input("Expiration Date :  ")
         year = int(input("Year of Manufacture: "))
         new_product =(product_id,name, price, manufacturer, weight, expiration_date, year)
         self.products.append(new_product)
         print(new_product)
         print("Product added successfully!") 
    def add_new_healthy_product(self):
         product_id = input("Product ID: ")
         name= input("healthy Product Name: ")
         price = float(input("healthy Product Price: "))
         edit_change_calories= float(input("new calories by gram: "))
         expiration_date = input("Expiration Date:  ")
         manufacturer = input("Manufacturer: ")
         weight = float(input("Weight (grams): "))
         components = input("Components (comma-separated): ")
         year = int(input("Year of Manufacture: "))
         new_product=(product_id,name,price,edit_change_calories,expiration_date,manufacturer,weight,components,year)
         self.healthy_products.append(new_product)
         print(new_product)
         print("helthy Product added successfully!") 
    def edit_calories(self):
               new_calories=float(input(("Please add the required calories by gram:      ")))
               if new_calories > 0:
                 if self.calories == 0 :
                
                    self.calories =new_calories
                    print("calories updated successfully")
                    print(f"caloried after updateL{self.calories}")
                 else:
                      print("calories >0")
               else:
                   print("Please enter a positive value")    
    def change_id(self):
         new_id = input("Enter new product ID: ")
         self.set_product_id(new_id)        
    def check_calories_and_components (self):
             return f" calories : {self.calories} ,components: {self.components}"
             
    def compute_total_calories(self):
               w = float(input("Please enter weight of the product :    "))
               total_calories= w * self.calories
               print(f"total_calories:{total_calories}")
    def display_all_products(self):
        for p in self.products:
          print("--------")
          p.print_details()
    def display_all_healthy_products(self):
       for h in self.healthy_products:
          print("--------")
          h.print_details()
        
    
    def cashier_system(self):
        print("1. Product")
        print("2. Healthy")
        try:
            x = int(input("Please enter your choice (1, 2): "))
            
            if x == 1:
                while True:
                 print("""        -menu-
                       *********************************
                        1- add new product
                        2- display product details
                        3- Change/Edit product_ID
                        4- Exit the Product subsystem
                        5-Exit the whole supermarket cashier system
                      """ )
                 try:
                     choice=int(input("please enter your choice"))
                 except ValueError:
                        print("Error: Please enter a valid number")
                        continue
            
             
                 if choice ==1 :
                    self.add_new_product()
                 elif choice==2 :
                    self.print_details()
                 elif choice==3:
                    self.change_id()
        
                 elif choice==4:
                    print("sup system exit successfuly")
                    exit()
                 elif choice==5:
                    print(f"""    receipt
                         **********************
                         transaction_num: {random.randint(1000,10000)}
                          product_name:{self.product_name}
                          Product_price:{self.product_price}
                          """)
                    sys.exit()
   
        except ValueError:
            print("Invalid input, please enter a number")
        
        if x==2:
         while True:
                 print("""           -menu-
                       ****************************************
                        1- add new helthy product
                        2- displayhelthy product details
                        3- Change/Edit calories (calories by 1 gram)
                        4- chech calories and components of helthy product
                        5- Compute total calories of the Healthy Product based on the weight (by gram)
                        6- Exit the whole supermarket cashier system
                        7- Exit the supermarket cashier system
                       """ )
                 try:
                     choice=int(input("please enter your choice"))
                 except ValueError:
                        print("Error: Please enter a valid number")
                        continue
                 if choice==1:
                     self.add_new_healthy_product()

                 elif choice==2:
                   self.print_details()
                 elif choice ==3:
                   self.edit_calories()
                 elif  choice ==4 :
                  print(self.check_calories_and_components())
                 elif choice==5 :
                  self.compute_total_calories()
                 elif choice==6:
                  print("Sub system exit successfully") 
                  exit()
                 elif choice==7 :
                  print("whole supermarket cashier system exit successfully")
                  print(f"""    receipt
                         **********************
                         transaction_num: {random.randint(1000,10000)}
                          product_name:{self.product_name}
                          Product_price:{self.product_price}
                          product_calories_components:{self.check_calories_and_components()}
                          """) 
                             
                 sys.exit()
                
        else:
             print("Invalid input, please enter a number")
 
print("*********welcome to supermarket system*********")   
product_id = input("Product ID: ")
name= input("healthy /Product Name: ")
price = float(input("healthy /Product Price(LE): "))
edit_change_calories= float(input("new calories by gram: "))
expiration_date = input("Expiration Date:  ")
manufacturer = input("Manufacturer: ")
weight = float(input("Weight (grams): "))
components = input("Components (comma-separated): ")

s1=CaloriesComponents(product_id,name,price,manufacturer,weight,expiration_date,2027,components,edit_change_calories)
while True:
    t=input("do you want to continue?(y/n):    ")
    if t=="y":
        s1.cashier_system()
    elif t=="n":
        print("""
              ---------------------------------
              | THANKS FOR CHOOSING US |
              |     VIST US AGAIN       |   
              """)
        break
    else:
        print("wrong choice! enter 'y' for YES or 'n' for NO")
               
               





    


