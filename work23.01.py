# import math
#
# class Point:
#     def __init__(self, x, y):
#         self.x=x
#         self.y=y
#
#     def distance_to_origin(self):
#         return math.sqrt(self.x**2+self.y**2)
#
#     def getPoint(self):
#         return [self.x, self.y]
#
# class PointColor(Point):
#     def __init__(self, x, y, color):
#         super().__init__(x, y)
#         self.color=color
#
#     def getColor(self):
#         return self.color
#
# p_color=PointColor(10, 10, "Red")
# print(f"Координаты: {p_color.getPoint()}, Цвет: {p_color.getColor()}")
# print(f"Расстояние до начала координат: {p_color.distance_to_origin()}")
#
#
# class Pet:
#     def __init__(self, name, breed):
#         self.name=name
#         self.breed=breed
#
#     def Sound(self):
#         pass
#
#     def Show(self):
#         print(f"Имя животного: {self.name}")
#
#     def Type(self):
#         print(f"Порода/Вид: {self.breed}")
#
#
# class Dog(Pet):
#     def Sound(self):
#         print("Гав-гав!")
#
# class Cat(Pet):
#     def Sound(self):
#         print("Мяу!")
#
# class Parrot(Pet):
#     def Sound(self):
#         print("чирик!")
#
# class Hamster(Pet):
#     def Sound(self):
#         print("хрум-хрум!")
#
# dog1=Dog("Шурик", "Овчарка")
# dog1.Show()
# dog1.Type()
# dog1.Sound()
# cat1=Cat("Шурик", "Овчарка")
# cat1.Show()
# cat1.Type()
# cat1.Sound()
# parrot1=Parrot("Шурик", "Овчарка")
# parrot1.Show()
# parrot1.Type()
# parrot1.Sound()
# hamster1=Hamster("Шурик", "Овчарка")
# hamster1.Show()
# hamster1.Type()
# hamster1.Sound()
#
# class Employer:
#     def Print(self):
#         print("This is Employer class")
#
# class President(Employer):
#     def Print(self):
#         print("Президент: управление страной.")
#
# class Manager(Employer):
#     def Print(self):
#         print("Менеджер: координация работы.")
#
# class Worker(Employer):
#     def Print(self):
#         print("Рабочий: выполнение производственных задач.")
#
#
# staff=[Employer(), President(), Manager(), Worker()]
#
# for person in staff:
#     person.Print()



import random

class Unit:
    def __init__(self, team):
        self.id=random.randint(1000, 9999)
        self.team=team

class Hero(Unit):
    def __init__(self, team):
        super().__init__(team)
        self.level=1

    def level_up(self):
        self.level+=1
        print(f"Уровень героя команды {self.team} поднят до {self.level}")


class Soldier(Unit):
    def follow_hero(self, hero):
        print(f"Солдат {self.id} следует за героем {hero.id}")


hero1=Hero(team=1)
hero2=Hero(team=2)

army1=[]
army2=[]

for _ in range(10):
    team_choice=random.randint(1, 2)
    new_soldier=Soldier(team=team_choice)

    if team_choice==1:
        army1.append(new_soldier)
    else:
        army2.append(new_soldier)


print(f"В первой команде {len(army1)} солдат.")
print(f"Во второй команде {len(army2)} солдат.")


if len(army1)>len(army2):
    hero1.level_up()
elif len(army2)>len(army1):
    hero2.level_up()
else:
    print("Ничья! Уровни героев остаются прежними.")

if army1:
    test_soldier = army1[0]
    test_soldier.follow_hero(hero1)
    print(f"ID солдата: {test_soldier.id}, ID героя: {hero1.id}")