class person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
    
    def get_age(self):
        return self.__age
    
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else: 
            print("Invalid Age")
p = person("Meet", 26)
print(p.get_age())
p.set_age(30)
print(p.get_age())
p.set_age(10)