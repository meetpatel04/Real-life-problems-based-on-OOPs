class emp:
    company_name = "Techify"
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    @classmethod
    def change_company(cls, new_name):
        cls.company_name = new_name

    @staticmethod
    def is_valid_age(age):
        return age >= 18
    
Employee = emp("Meet", 25)
print(Employee.company_name)
emp.change_company("NewTech")
print(Employee.company_name)
print(emp.is_valid_age(17))