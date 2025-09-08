from datetime import datetime

class car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    def display_info(self):
        print(f"Car: {self.brand} {self.model}, Year: {self.year}")
    def is_old(self):
        current_year = datetime.now().year
        age = current_year - self.year
        return age > 5
car1 = car("Toyota", "Innova", "2024")
car1.display_info()
print("Is old:", car1.is_old)
    