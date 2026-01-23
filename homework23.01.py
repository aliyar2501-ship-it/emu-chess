# class Device:
#     def __init__(self, brand, model, power):
#         self.brand=brand
#         self.model=model
#         self.power=power
#
#     def turn_on(self):
#         print(f"{self.brand} {self.model} включен(а).")
#
#     def turn_off(self):
#         print(f"{self.brand} {self.model} выключен(а).")
#
# class CoffeeMachine(Device):
#     def make_coffee(self):
#         print(f"Кофемашина {self.brand} готовит вкусный кофе.")
#
# class Blender(Device):
#     def blend(self):
#         print(f"Блендер {self.brand} измельчает продукты на мощности {self.power} Вт.")
#
# class MeatGrinder(Device):
#     def make_mince(self):
#         print(f"Мясорубка {self.brand} превращает мясо в фарш.")
#
# coffee1=CoffeeMachine("DeLonghi", "Magnifica", 1450)
# coffee1.turn_on()
# coffee1.make_coffee()
# coffee1.turn_off()
# blender1=Blender("Polaris", "PHB-1476", 1400)
# blender1.turn_on()
# blender1.blend()
# blender1.turn_off()
# meat1=MeatGrinder("Moulinex", "HV3 ME-301132", 1700)
# meat1.turn_on()
# meat1.make_mince()
# meat1.turn_off()
#
# class Ship:
#     def __init__(self, name, displacement, max_speed):
#         self.name=name
#         self.displacement=displacement
#         self.max_speed=max_speed
#
#     def sail(self):
#         print(f"Корабль '{self.name}' вышел в открытое море.")
#
#     def info(self):
#         print(f"Корабль: {self.name} | Водоизмещение: {self.displacement} т | Скорость: {self.max_speed} узлов")
#
# class Frigate(Ship):
#     def launch_sonar(self):
#         print(f"Фрегат '{self.name}' активировал сонар для поиска подлодок.")
#
# class Destroyer(Ship):
#     def rocket_attack(self):
#         print(f"Эсминец '{self.name}' произвел запуск ракет по цели.")
#
# class Cruiser(Ship):
#     def air_defense(self):
#         print(f"Крейсер '{self.name}' развернул систему ПВО для защиты флота.")
#
#
# frigate=Frigate("Loincy", 6500, 36)
# frigate.sail()
# frigate.info()
# frigate.launch_sonar()
# destroyer=Destroyer("Brave", 8500, 32)
# destroyer.info()
# destroyer.rocket_attack()
# cruiser=Cruiser("Linkor", 7500, 28)
# cruiser.info()
# cruiser.air_defense()
#
# class Square:
#     def __init__(self, side):
#         self.side=side
#
# class Circle:
#     def __init__(self, radius):
#         self.radius=radius
#
# class InscribedCircle(Square, Circle):
#     def __init__(self, side):
#         Square.__init__(self, side)
#         Circle.__init__(self, side/2)
#
#     def info(self):
#         print(f"Квадрат со стороной {self.side}")
#         print(f"Вписанная окружность с радиусом {self.radius}")
#
# shape=InscribedCircle(10)
# shape.info()


class Wheeles:
    def set_wheeles(self, count):
        self.wheeles_count=count
        print(f"Установлено {count} колеса")

class Engine:
    def set_engine(self, power):
        self.p=power
        print(f"Двигатель мощностью {power} л.с.")

class Doors:
    def set_doors(self, count):
        self.d=count
        print(f"Дверей {count}")

class Car(Wheeles, Engine, Doors):
    def __init__(self, model):
        self.model = model
    def drive(self):
        print(f"Автомобиль {self.model} поехал!")


my_car=Car("Vaz 2107")
my_car.set_wheeles(4)
my_car.set_engine(1200)
my_car.set_doors(4)
my_car.drive()