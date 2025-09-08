class Employee:
    def __init__(self, name):
        self.name = name
    def calculate_pay(self):
        raise NotImplementedError("subclass must implement")

class SalariedEmpployee(Employee):
    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary
    
    def calculate_pay(self):
        return self.monthly_salary

class HourlyEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self):
        return self.hourly_rate * self.hours_worked
        
emp1 = SalariedEmpployee("Alice", 50000)
emp2 = HourlyEmployee("Andrew", 1200, 1000)
print(emp1.name, "Pay:", emp1.calculate_pay())
print(emp2.name, "Pay:", emp2.calculate_pay())