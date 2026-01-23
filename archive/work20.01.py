# class Box:
#     def __init__(self, volume):
#         self.volume = volume
#
#     def __add__(self, other):
#         if isinstance(other, Box):
#             return Box(self.volume+other.volume)
#         elif isinstance(other, (int, float)):
#             return Box(self.volume + other)
#         return NotImplemented
#
#     def __str__(self):
#         return f"{self.volume}"
#
# b1=Box(10)
# b2=Box(5)
# b3=b1+b2
# print(b3)


# class Game:
#     def __init__(self, name):
#         self._name=name
#     def getName(self):
#         return self._name
#
# class PCGames(Game):
#     def __init__(self, name, platform="Steam"):
#         super().__init__(name)
#         self.platform=platform
#
# class PS4Games(Game):
#     def __init__(self, name, exclusive=True):
#         super().__init__(name)
#         self.exclusive=exclusive
#
# class XboxGames(Game):
#     def __init__(self, name, game_pass=True):
#         super().__init__(name)
#         self.game_pass=game_pass
#
# class MobileGames(Game):
#     def __init__(self, name, free_to_play=True):
#         super().__init__(name)
#         self.free_to_play=free_to_play
#
# games_list=[PCGames("Dota 2"), PS4Games("God of War"), XboxGames("Halo"), MobileGames("PUBG Mobile")]
#
# for game in games_list:
#     print(f"Игра: {game.getName()} | Тип: {type(game).__name__}")




class Country:
    def __init__(self, name):
        self.name=name
        self.__population=0

    def setPopulation(self, value):
            self.__population=value

    def getPopulation(self):
        return self.__population

class Russia(Country):
    def __init__(self):
        super().__init__("Russia")

class Canada(Country):
    def __init__(self):
        super().__init__("Canada")

class Germany(Country):
    def __init__(self):
        super().__init__("Germany")

ru=Russia()
ru.setPopulation(144000000)

ca=Canada()
ca.setPopulation(38000000)

ge=Germany()
ge.setPopulation(83000000)

countries=[ru, ca, ge]

for country in countries:
    print(f"Страна: {country.name}, Население: {country.getPopulation()}")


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