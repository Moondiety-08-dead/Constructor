# oops are like base of osmething with class and objects

# class Car:
#     name = "Toyota"
#     model = "2028"    => Class

# C1 = Car()
# print(C1.name)
# print(C1.model)  => Object

class Cars:
    def __init__(self , name , model, year):
        self.name = name
        self.model = model
        self.year = year
    def start(self):
        print(f"{self.name} is started")
    def stop(self):
        print(f"{self.name} is stopped")
    def describe(self):
        print(f"{"name":<7}: {self.name}\n{"model":<7} : {self.model}\n{'year':<7} : {self.year}")

c1 = Cars("Mahindra","Thar",2025)
c1.start()
c2 = Cars("Honda","civic",2022)
c2.stop()

c1.describe()