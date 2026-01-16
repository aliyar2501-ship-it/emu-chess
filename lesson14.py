# class Fruit: pass
#
# a=Fruit()
# b=Fruit()
#
# a.name='apple'
# a.weight=120
# b.name='orange'
# b.weight=150
#
# print(a.name,a.weight)
# print(b.name, b.weight)
#
# b.weight-=10
# print(b.name, b.weight)
#
# c=Fruit()
# c.name='lemon'
# c.color='yellow'
# print(c.name, c.color)


# class Greeter:
#     def hello_world(self):
#         print('Привет, мир!')
#
#     def greeting(self, name):
#         print('Привет, {}!'.format(name))
#
#     def start_talking(self, name, weather_is_good):
#         print("Привет, {}!".format(name))
#         if weather_is_good:
#             print('Хорошая погода, не так ли?')
#         else:
#             print('Отвратительная погода, не так ли?')
#
# greet=Greeter()
# greet.hello_world()
# greet.greeting('Петя')
# greet.start_talking('Саша', True)


# class Car:
#     def start_engine(self):
#         global engine_on=True
#     def drive_to(self, city):
#         if engine_on:
#             print('Едем в город'.format(city))


'''
class Car:
    def __init__(self):
        self.engine_on=False
    def start_engine(self):
        self.engine_on=True
    def drive_to(self, city):
        print('Едем в город {}'.format(city))

c=Car()
c.start_engine()
c.drive_to("Владивосток")'''


# class Car:
#     def __init__(self, model):
#         self.model=model
#     @property
#     def model(self):
#         return self.__model
#     @model.setter
#     def model(self, model):
#         if model<2000:
#             self.__model=2000
#         elif model>2018:
#             self.__model=2018
#         else:
#             self.__model=model
#     def getCarModel(self):
#         return "Год выпуска модели"+str(self.model)
#
# carA=Car(2088)
# print(carA.getCarModel())


