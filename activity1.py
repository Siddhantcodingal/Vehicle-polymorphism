class Bmw:
    def model(self):
        print("The model of the car is the BMW m4.")
    def engine(self):
        print("The engine of the car is a 3L turbocharged inline six.")
    def horsepower(self):
        print("The horsepower of the car is 500 hp.")
class Ferrari:
    def model(self):
        print("The model of the car is the Ferrari sf90.")
    def engine(self):
        print("The engine of the car is a 4L twin-turbo V8.")
    def horsepower(self):
        print("The horsepower of the car is 1000 hp.")
b1=Bmw()
f1=Ferrari()
for vehicle in (b1,f1):
    vehicle.model()
    vehicle.engine()
    vehicle.horsepower()
