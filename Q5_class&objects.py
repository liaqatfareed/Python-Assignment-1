class Car:

    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)
        print("Price:", self.price)

    
    def age_of_car(self):
        return 2026 - self.year

car1 = Car("Toyota", "Corolla", 2020, 4500000)

car2 = Car("Honda", "Civic", 2022, 5500000)



car1.display_info()
print("Age of car:", car1.age_of_car(), "years")

print()


car2.display_info()
print("Age of car:", car2.age_of_car(), "years")