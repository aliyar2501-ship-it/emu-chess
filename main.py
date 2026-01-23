import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to_origin(self):
        # Формула: sqrt(x^2 + y^2)
        return math.sqrt(self.x**2 + self.y**2)

    def getPoint(self):
        return [self.x, self.y]

class PointColor(Point):
    def __init__(self, x, y, color):
        # Вызываем конструктор родителя для x и y
        super().__init__(x, y)
        self.color = color

    def getColor(self):
        return self.color

# Пример использования:
p_color = PointColor(3, 4, "Red")
print(f"Координаты: {p_color.getPoint()}, Цвет: {p_color.getColor()}")
print(f"Расстояние до начала координат: {p_color.distance_to_origin()}")




class Pet:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def Sound(self):
        pass  # Будет переопределено

    def Show(self):
        print(f"Имя животного: {self.name}")

    def Type(self):
        print(f"Подвид/Порода: {self.breed}")

class Dog(Pet):
    def Sound(self):
        print("Гав-гав!")

class Cat(Pet):
    def Sound(self):
        print("Мяу!")

class Parrot(Pet):
    def Sound(self):
        print("Полли хочет крекер!")

class Hamster(Pet):
    def Sound(self):
        print("Хрум-хрум!")

# Пример:
my_dog = Dog("Шарик", "Овчарка")
my_dog.Show()
my_dog.Sound()




class Employer:
    def Print(self):
        print("This is Employer class")

class President(Employer):
    def Print(self):
        print("Это Президент: стратегическое управление компанией.")

class Manager(Employer):
    def Print(self):
        print("Это Менеджер: координация работы отделов.")

class Worker(Employer):
    def Print(self):
        print("Это Рабочий: выполнение производственных задач.")

# Демонстрация
staff = [Employer(), President(), Manager(), Worker()]

for person in staff:
    person.Print()

import random


# Базовый класс для всех юнитов
class Unit:
    def __init__(self, team):
        self.id = random.randint(1000, 9999)  # Уникальный номер
        self.team = team


# Класс Героя
class Hero(Unit):
    def __init__(self, team):
        super().__init__(team)
        self.level = 1

    def level_up(self):
        self.level += 1
        print(f"Уровень героя команды {self.team} поднят до {self.level}!")


# Класс Солдата
class Soldier(Unit):
    def follow_hero(self, hero):
        print(f"Солдат {self.id} следует за героем {hero.id}")


# --- Основная ветка программы ---

# 1. Создаем героев для двух команд
hero1 = Hero(team=1)
hero2 = Hero(team=2)

# 2. Создаем списки для солдат
army1 = []
army2 = []

# 3. Генерируем солдат (например, 10 человек)
for _ in range(10):
    team_choice = random.randint(1, 2)
    new_soldier = Soldier(team=team_choice)

    if team_choice == 1:
        army1.append(new_soldier)
    else:
        army2.append(new_soldier)

# 4. Выводим численность команд
print(f"В первой команде {len(army1)} солдат.")
print(f"Во второй команде {len(army2)} солдат.")

# 5. Увеличиваем уровень героя победившей команды
if len(army1) > len(army2):
    hero1.level_up()
elif len(army2) > len(army1):
    hero2.level_up()
else:
    print("Ничья! Уровни героев остаются прежними.")

# 6. Отправляем солдата за героем и выводим ID
if army1:
    test_soldier = army1[0]
    test_soldier.follow_hero(hero1)
    print(f"ID солдата: {test_soldier.id}, ID героя: {hero1.id}")



class Wheels:
    def set_wheels(self, count):
        self.wheels_count = count
        print(f"Установлено колес: {count}")

class Engine:
    def set_engine(self, horse_power):
        self.hp = horse_power
        print(f"Двигатель мощностью {horse_power} л.с. готов.")

class Doors:
    def set_doors(self, count):
        self.doors_count = count
        print(f"Установлено дверей: {count}")

class Car(Wheels, Engine, Doors):
    def __init__(self, model):
        self.model = model

    def drive(self):
        print(f"Автомобиль {self.model} поехал!")

# Использование
my_car = Car("Tesla Model S")
my_car.set_wheels(4)
my_car.set_engine(670)
my_car.set_doors(5)
my_car.drive()




class Wheels:
    def set_wheels(self, count):
        self.wheels_count = count
        print(f"Установлено колес: {count}")

class Engine:
    def set_engine(self, horse_power):
        self.hp = horse_power
        print(f"Двигатель мощностью {horse_power} л.с. готов.")

class Doors:
    def set_doors(self, count):
        self.doors_count = count
        print(f"Установлено дверей: {count}")

class Car(Wheels, Engine, Doors):
    def __init__(self, model):
        self.model = model

    def drive(self):
        print(f"Автомобиль {self.model} поехал!")

# Использование
my_car = Car("Tesla Model S")
my_car.set_wheels(4)
my_car.set_engine(670)
my_car.set_doors(5)
my_car.drive()



import json

class Shape:
    def Show(self):
        pass

    def Save(self, filename):
        # Метод сохранения общих данных (название класса и атрибуты)
        data = {"type": self.__class__.__name__, "props": self.__dict__}
        with open(filename, "a") as f:
            f.write(json.dumps(data) + "\n")

    @staticmethod
    def Load(filename):
        shapes = []
        with open(filename, "r") as f:
            for line in f:
                data = json.loads(line)
                # Создаем объект нужного класса динамически
                cls = globals()[data["type"]]
                obj = cls.__new__(cls)
                obj.__dict__.update(data["props"])
                shapes.append(obj)
        return shapes

class Square(Shape):
    def __init__(self, x, y, side):
        self.x, self.y, self.side = x, y, side

    def Show(self):
        print(f"Квадрат: верхний угол ({self.x}, {self.y}), сторона {self.side}")

class Rectangle(Shape):
    def __init__(self, x, y, w, h):
        self.x, self.y, self.w, self.h = x, y, w, h

    def Show(self):
        print(f"Прямоугольник: угол ({self.x}, {self.y}), размер {self.w}x{self.h}")

class Circle(Shape):
    def __init__(self, x, y, r):
        self.x, self.y, self.r = x, y, r

    def Show(self):
        print(f"Окружность: центр ({self.x}, {self.y}), радиус {self.r}")

# --- Демонстрация ---
file_name = "shapes.txt"

# 1. Создаем список фигур
original_shapes = [
    Square(0, 0, 10),
    Rectangle(5, 5, 20, 30),
    Circle(10, 10, 7)
]

# 2. Сохраняем (очистим файл перед записью)
open(file_name, 'w').close()
for s in original_shapes:
    s.Save(file_name)

# 3. Загружаем в новый список
new_shapes = Shape.Load(file_name)

# 4. Отображаем
print("Загруженные фигуры:")
for s in new_shapes:
    s.Show()