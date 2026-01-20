class Vehicle:
    def drive(self):
        print('Транспортное средство движется.')

class Car(Vehicle):
    def drive(self):
        print('Машина едет по дороге, вращая 4 колеса.')

class Bicycle(Vehicle):
    def drive(self):
        print('Велосипед едет бесшумно пока водитель крутит педали.')

class Boat(Vehicle):
    def drive(self):
        print('Лодка плавает по воде, оставляя за собой след.')

vehicles = [Car(), Bicycle(), Boat()]

for transport in vehicles:
    transport.drive()