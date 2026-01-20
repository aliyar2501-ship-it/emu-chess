# class Person:
#     def __init__(self, full_name="", birth_date="", phone="", city="", country="", address=""):
#         self.__full_name=full_name
#         self.__birth_date=birth_date
#         self.__phone=phone
#         self.__city=city
#         self.__country=country
#         self.__address=address
#
#     def input_data(self):
#         self.__full_name = input('Имя: ')
#         self.__birth_date = input('дата рождения: ')
#         self.__phone = input('Телефон: ')
#         self.__city = input('Город: ')
#         self.__country = input('Страна: ')
#         self.__address = input('Адрес: ')
#
#     def display(self):
#         print(f"ФИО: {self.__full_name} Дата рождения: {self.__birth_date}\n"
#               f"Телефон: {self.__phone} Город: {self.__city}\n"
#               f"Страна: {self.__country} Адрес: {self.__address}")
#
# person1=Person()
# person1.input_data()
# person1.display()
#
#
# class City:
#     def __init__(self, name="", region="", civilians="", country="", address=""):
#         self.__name=name
#         self.__region=region
#         self.__civilians=civilians
#         self.__country=country
#         self.__address=address
#
#     def input_data(self):
#         self.__name = input('Город: ')
#         self.__region = input('Регион города: ')
#         self.__civilians = input('количество жителей: ')
#         self.__country = input('Страна: ')
#         self.__address = input('Почтовый индекс: ')
#
#     def display(self):
#         print(f"Город: {self.__name} Регион: {self.__region}\n"
#               f"Население: {self.__civilians}\n"
#               f"Страна: {self.__country} Почтовый индекс: {self.__address}")
#
# city1=City()
# city1.input_data()
# city1.display()
#
#
# class Country:
#     def __init__(self, name="", continent="", civilians="", capital="", cities="", phone=""):
#         self.__name=name
#         self.__continent=continent
#         self.__civilians=civilians
#         self.__capital=capital
#         self.__cities=cities
#         self.__phone=phone
#
#     def input_data(self):
#         self.__name = input('Страна: ')
#         self.__continent = input('Континент: ')
#         self.__civilians = input('Население: ')
#         self.__capital = input('Столица: ')
#         self.__cities = input('Города: ')
#         self.__phone = input('Телефонный код: ')
#
#     def display(self):
#         print(f"Страна: {self.__name} Континент: {self.__continent}\n"
#               f"Население: {self.__civilians} Телефонный код: {self.__phone}\n"
#               f"Столица: {self.__capital} Города: {self.__cities}")
#
# country1=Country()
# country1.input_data()
# country1.display()


# import math
#
# class Fraction:
#     def __init__(self, numerator=0, denominator=1):
#         self.__numerator=numerator
#         if denominator==0:
#             raise ValueError("Знаменатель не равен нулю.")
#         self.__denominator=denominator
#
#     def get_numerator(self):
#         return self.__numerator
#
#     def set_numerator(self, value):
#         self.__numerator=value
#
#     def get_denominator(self):
#         return self.__denominator
#
#     def set_denominator(self, value):
#         if value==0:
#             raise ValueError("Знаменатель не равен нулю.")
#         self.__denominator=value
#
#     def input_fraction(self):
#         self.__numerator=int(input("Числитель: "))
#         d=int(input("Знаменатель: "))
#         if d==0:
#             print("Ошибка: знаменатель не может быть нулем. Установлено значение 1.")
#             self.__denominator=1
#         else:
#             self.__denominator=d
#
#     def display(self):
#         print(f"{self.__numerator}/{self.__denominator}")
#
# f2=Fraction()
# f2.input_fraction()
# f2.display()




class User:
    def __init__(self, name, age):
        self.__name=name
        self.__age=age

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name=name

    def get_age(self):
        return self.__age

    def set_age(self, age):
        self.__age=age

user=User("Алексей", 25)
print(user.get_name())
user.set_age(26)
print(user.get_age())



class Country:
    pass

class Russia(Country):
    def set_population(self, population):
        self.population=population

    def get_population(self):
        return f"Население России: {self.population} чел."

class Canada(Country):
    def set_population(self, population):
        self.population=population

    def get_population(self):
        return f"Население Канады: {self.population} чел."

class Germany(Country):
    def set_population(self, population):
        self.population=population

    def get_population(self):
        return f"Население Германии: {self.population} чел."


ru=Russia()
ru.set_population(146000000)
de=Germany()
de.set_population(83000000)
print(ru.get_population())
print(de.get_population())





class Games:
    Year=0

    def __init__(self, year):
        Games.Year=year
        self.name="Базовое название игры"

    def getName(self):
        return self.name


class PCGames(Games):
    def __init__(self, year, name, os_requirement):
        super().__init__(year)
        self.name=name
        self.os_requirement=os_requirement

    def getName(self):
        return f"PC Game: {self.name} (OS: {self.os_requirement})"

class PS4Games(Games):
    def __init__(self, year, name, dualshock_support):
        super().__init__(year)
        self.name=name
        self.dualshock_support=dualshock_support

    def getName(self):
        support="Yes" if self.dualshock_support else "No"
        return f"PS4 Game: {self.name} (DualShock Support: {support})"

class XboxGames(Games):
    def __init__(self, year, name, game_pass_available):
        super().__init__(year)
        self.name=name
        self.game_pass_available=game_pass_available

    def getName(self):
        status="Available" if self.game_pass_available else "Not in Pass"
        return f"Xbox Game: {self.name} (Game Pass: {status})"

class MobileGames(Games):
    def __init__(self, year, name, platform):
        super().__init__(year)
        self.name=name
        self.platform=platform

    def getName(self):
        return f"Mobile Game: {self.name} (Platform: {self.platform})"


pc_game = PCGames(2023, "Cyberpunk 2077", "Windows 11")
ps4_game = PS4Games(2018, "God of War", True)
xbox_game = XboxGames(2021, "Halo Infinite", True)
mobile_game = MobileGames(2020, "Genshin Impact", "Android")

print(f"Общий год выпуска: {Games.Year}")
print(pc_game.getName())
print(ps4_game.getName())
print(xbox_game.getName())
print(mobile_game.getName())


class Vehicle:
    def drive(self):
        print("Это транспортное средство движется.")

class Car(Vehicle):
    def drive(self):
        print("Машина едет по дороге, вращая четыре колеса.")

class Bicycle(Vehicle):
    def drive(self):
        print("Велосипед бесшумно катится, пока водитель крутит педали.")

class Boat(Vehicle):
    def drive(self):
        print("Лодка плывет по воде, оставляя за собой след.")

vehicles = [Car(), Bicycle(), Boat()]

for transport in vehicles:
    transport.drive()