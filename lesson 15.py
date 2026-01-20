# class Cat:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def info(self):
#         print(f"I am a cat. My name is {self.name}. I am {self.age} years old.")
#     def make_sound(self):
#         print("Meow")
#
# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def info(self):
#         print(f"I am a dog. My name is {self.name}. I am {self.age} years old.")
#     def make_sound(self):
#         print("Bark")
#
#
# cat1 = Cat("Kitty", 2.5)
# dog1 = Dog("Fluffy", 4)
# for animal in (cat1, dog1):
#     animal.make_sound()
#     animal.info()
#     animal.make_sound()


# class T1:
#     def __init__(self):
#         self.n = 10
#     def total(self, a):
#         return self.n + int(a)
# class T2:
#     def __init__(self):
#         self.string = 'Hi'
#     def total(self, a):
#         return len(self.string + str(a))
#
# t1=T1()
# t2=T2()
# print(t1.total(35))
# print(t2.total(35))


# from math import pi
#
# class Circle:
#     def __init__(self, radius):
#         self.radius=radius
#     def area(self):
#         return pi * self.radius ** 2
#     def perimeter(self):
#         return 2 * pi * self.radius
#
# class Square:
#     def __init__(self, side):
#         self.side=side
#     def area(self):
#         return self.side * self.side
# def perimeter(self):
#     return 4*self.side
#
# class Rectangle:
#     def init (self, width, height):
#         self.width=width
#         self.height=height
#     def area(self):
#         return self.width * self.height
#     def perimeter(self):
#         return 2 * (self.width + self.height)
#
# rect=Rectangle(10, 15)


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

countries = [ru, ca, ge]

for country in countries:
    print(f"Страна: {country.name}, Население: {country.getPopulation()}")


