class Car:
    # الف
    def __init__(self, brand, model, year, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = mileage
        self.service_history = []

    # ب
    def add_service(self, km):
        if len(self.service_history) == 0 or km > self.service_history[-1]:
            self.service_history.append(km)
        else:
            print("Error:", km, "is not greater than the last service.")

    # ج
    def needs_service(self):
        if len(self.service_history) == 0:
            return True
        return self.mileage - self.service_history[-1] > 10000

    # د
    def __str__(self):
        return "Brand: " + self.brand + ", Model: " + self.model + ", Year: " + str(self.year) + ", Mileage: " + str(self.mileage)

    # هـ
    def __eq__(self, other):
        return self.brand == other.brand and self.model == other.model


# و
car1 = Car("Toyota", "Corolla", 2018, 55000)
car2 = Car("Peugeot", "206", 2015, 120000)

car1.add_service(30000)
car1.add_service(50000)
car1.add_service(40000)

car2.add_service(80000)
car2.add_service(100000)

print(car1)
print(car2)

print("car1 == car2:", car1 == car2)

print("Car 1 needs service:", car1.needs_service())
print("Car 2 needs service:", car2.needs_service())