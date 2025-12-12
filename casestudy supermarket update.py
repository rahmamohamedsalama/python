import sys
import random

class Product:
    _supermarket_name = "Carrefour"
    
    def __init__(self, product_id, product_name, product_price, manufacturer, weight, expiration_date, year):
        self.__product_id = product_id
        self.product_name = product_name
        self.product_price = product_price
        self.manufacturer = manufacturer
        self.weight = weight
        self.expiration_date = expiration_date
        self.year = year
    
    def set_product_id(self, product_id):
        self.__product_id = product_id
    
    def get_product_id(self):
        return self.__product_id
    
    def print_details(self):
        print(f"Super Market Name: {Product._supermarket_name}")
        print(f"Product Name: {self.product_name}")
        print(f"Product Price: {self.product_price}")
        print(f"Manufacturer: {self.manufacturer}")
        print(f"Weight: {self.weight}")
        print(f"Expiration Date: {self.expiration_date}")
        print(f"Year: {self.year}")
        print(f"Product ID: {self.get_product_id()}")


class Healthy(Product):
    def __init__(self, product_id, product_name, product_price, manufacturer, weight, expiration_date, year, components, calories=0.0):
        super().__init__(product_id, product_name, product_price, manufacturer, weight, expiration_date, year)
        self.components = components
        self.calories = calories
    
    def print_details(self):
        print(f"Calories: {self.calories}")
        print(f"Components: {self.components}")
        super().print_details()


class SupermarketSystem(Healthy):
    products = []
    healthy_products = []

    def __init__(self):
        pass

    def add_new_product(self):
        product_id = input("Product ID: ")
        product_name = input("Product Name: ")
        price = float(input("Product Price: "))
        manufacturer = input("Manufacturer: ")
        weight = float(input("Weight: "))
        expiration_date = input("Expiration Date: ")
        year = int(input("Year: "))
        new_product = Product(product_id, product_name, price, manufacturer, weight, expiration_date, year)
        SupermarketSystem.products.append(new_product)
        print("Product added successfully!")
        new_product.print_details()

    def add_new_healthy_product(self):
        product_id = input("Product ID: ")
        name = input("Healthy Product Name: ")
        price = float(input("Healthy Product Price: "))
        calories = float(input("Calories per 1 gram: "))
        expiration_date = input("Expiration Date: ")
        manufacturer = input("Manufacturer: ")
        weight = float(input("Weight (grams): "))
        components = input("Components (comma-separated): ")
        year = int(input("Year: "))
        new_product = Healthy(product_id, name, price, manufacturer, weight, expiration_date, year, components, calories)
        SupermarketSystem.healthy_products.append(new_product)
        print("Healthy product added successfully!")
        new_product.print_details()

    def edit_calories(self):
        product_id = input("Enter Healthy Product ID to edit calories: ")
        found = False
        for p in self.healthy_products:
            if p.get_product_id() == product_id:
                found = True
                new_calories = float(input("Enter new calories: "))
                if new_calories > 0:
                    p.calories = new_calories
                    print("Calories updated successfully.")
                else:
                    print("Please enter a positive value.")
                break
        if not found:
            print("Product not found.")

    def change_id(self):
        product_type = input("Change ID for (1) Product or (2) Healthy Product? ")
        product_id = input("Enter current Product ID: ")
        found = False
        if product_type == "1":
            for p in self.products:
                if p.get_product_id() == product_id:
                    found = True
                    new_id = input("Enter new product ID: ")
                    p.set_product_id(new_id)
                    print("ID updated successfully!")
                    break
        elif product_type == "2":
            for h in self.healthy_products:
                if h.get_product_id() == product_id:
                    found = True
                    new_id = input("Enter new product ID: ")
                    h.set_product_id(new_id)
                    print("ID updated successfully!")
                    break
        if not found:
            print("Product not found.")

    def check_calories_and_components(self):
        product_id = input("Enter current Product ID: ")
        found = False
        for p in self.healthy_products:
            if p.get_product_id() == product_id:
                found = True
                print(f"Product ID: {p.get_product_id()}")
                print(f"Calories: {p.calories}")
                print(f"Components: {p.components}")
                print("---")
                break
        if not found:
            print(f"Healthy product with ID {product_id} not found.")

    def compute_total_calories(self):
        product_id = input("Enter Healthy Product ID to compute total calories: ")
        found = False
        for p in self.healthy_products:
            if p.get_product_id() == product_id:
                found = True
                try:
                    w = float(input("Please enter weight of the product (in grams): "))
                    if w <= 0:
                        print("Please enter a positive weight.")
                        return
                    total_calories = w * p.calories
                    print(f"Total calories for product '{p.product_name}': {total_calories} gram")
                except ValueError:
                    print("Invalid input, please enter a valid number for weight.")
                break
        if not found:
            print(f"Healthy product with ID {product_id} not found.")

    def cashier_system(self):
        print("1. Product")
        print("2. Healthy")
        try:
            x = int(input("Please enter your choice (1, 2): "))
            if x == 1:
                while True:
                    print("""        -menu-
                       *********************************
                        1- Add new product
                        2- Display product details
                        3- Change/Edit product ID
                        4- Display all added products
                        5- Exit the Product subsystem
                        6- Exit the whole supermarket cashier system
                      """)
                    try:
                        choice = int(input("Please enter your choice: "))
                    except ValueError:
                        print("Error: Please enter a valid number")
                        continue

                    if choice == 1:
                        self.add_new_product()
                    elif choice == 2:
                        if not self.products:
                            print("No products added yet.")
                        else:
                            product_id = input("Enter product ID to display: ")
                            available = False
                            for p in self.products:
                                if p.get_product_id() == product_id:
                                    print("**** Product Details ****")
                                    p.print_details()
                                    available = True
                                    break
                            if not available:
                                print(f"Product with ID {product_id} not found!")
                    elif choice == 3:
                        self.change_id()
                    elif choice == 4:
                        if not self.products:
                            print("No products added yet.")
                        else:
                            print("**** All Products ****")
                            for p in self.products:
                                print("--------")
                                p.print_details()
                    elif choice == 5:
                        print("Product subsystem exited successfully.")
                        break
                    elif choice == 6:
                        print("Whole supermarket cashier system exited successfully.")
                        if self.products:
                            last_product = self.products[-1]
                            print(f"""
                             RECEIPT
                            **********************
                         Transaction #: {random.randint(1000,10000)}
                         Product: {last_product.product_name}
                         Price: {last_product.product_price} LE
                         **********************
                           """)
                        sys.exit()
            elif x == 2:
                while True:
                    print("""           -menu-
                       ****************************************
                        1- Add new healthy product
                        2- Display healthy product details
                        3- Change/Edit calories (calories by 1 gram)
                        4- Check calories and components
                        5- Compute total calories by weight (gram)
                        6- Display all healthy products
                        7- Exit the healthy product subsystem
                        8- Exit whole supermarket cashier system
                       """)
                    try:
                        choice = int(input("Please enter your choice: "))
                    except ValueError:
                        print("Error: Please enter a valid number")
                        continue

                    if choice == 1:
                        self.add_new_healthy_product()
                    elif choice == 2:
                        if not self.healthy_products:
                            print("No healthy products added yet.")
                        else:
                            product_id = input("Enter healthy product ID to display: ")
                            available = False
                            for p in self.healthy_products:
                                if p.get_product_id() == product_id:
                                    print("**** Product Details ****")
                                    p.print_details()
                                    available = True
                                    break
                            if not available:
                                print(f"Product with ID {product_id} not found!")
                    elif choice == 3:
                        self.edit_calories()
                    elif choice == 4:
                        self.check_calories_and_components()
                    elif choice == 5:
                        self.compute_total_calories()
                    elif choice == 6:
                        if not self.healthy_products:
                            print("No healthy products added yet.")
                        else:
                            print("**** All Healthy Products ****")
                            for h in self.healthy_products:
                                print("--------")
                                h.print_details()
                    elif choice == 7:
                        print("Healthy product subsystem exited successfully.")
                        break
                    elif choice == 8:
                        print("Whole supermarket cashier system exited successfully.")
                        if self.healthy_products:
                            last_healthy = self.healthy_products[-1]
                            print(f"""
                               RECEIPT
                             **********************
                      Transaction: {random.randint(1000,10000)}
                      Product: {last_healthy.product_name}
                      Price: {last_healthy.product_price} LE
                      Calories: {last_healthy.calories}
                      Components: {last_healthy.components}
                          **********************
                             """)
                        sys.exit()
        except ValueError:
            print("Invalid input, please enter a number")


print("********* Welcome to Supermarket System *********")
system = SupermarketSystem()

while True:
    product_type = input("Enter type (1 for Product / 2 for Healthy Product): ")
    
    if product_type not in ['1', '2']:
        print("Invalid type! Please enter 1 or 2")
        continue

    if product_type == '1':
        system.add_new_product()
    elif product_type == '2':
        system.add_new_healthy_product()

    while True:
        t = input("Do you want to continue to cashier system? (y/n): ")
        if t == 'y':
            system.cashier_system()
            break
        elif t == 'n':
            print("""
              ---------------------------------
              | THANK YOU FOR CHOOSING US     |
              |        VISIT US AGAIN         |   
              ---------------------------------
              """)
            exit()
        else:
            print("Wrong choice! Enter 'y' for YES or 'n' for NO.")