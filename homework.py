# class Car:
#     def __init__(self, model="", year="", company="", engine="", color="", price=""):
#         self.__model=model
#         self.__year=year
#         self.__company=company
#         self.__engine=engine
#         self.__color=color
#         self.__price=price
#
#     def input_data(self):
#         self.__model = input('Модель машины: ')
#         self.__year = input('Год выпуска: ')
#         self.__company = input('Производитель: ')
#         self.__engine = input('Двигатель: ')
#         self.__color = input('Цвет: ')
#         self.__price = input('Цена: ')
#
#     def display(self):
#         print(f"Модель машины: {self.__model} Год выпуска: {self.__year}\n"
#               f"Производитель: {self.__company} Двигатель: {self.__engine}\n"
#               f"Цвет: {self.__color} Цена: {self.__price}")
#
# car1=Car()
# car1.input_data()
# car1.display()


# class Book:
#     def __init__(self, name="", year="", publisher="", genre="", author="", price=""):
#         self.__name=name
#         self.__year=year
#         self.__publisher=publisher
#         self.__genre=genre
#         self.__author=author
#         self.__price=price
#
#     def input_data(self):
#         self.__name = input('Название книги: ')
#         self.__year = input('Год выпуска: ')
#         self.__publisher = input('Издатель: ')
#         self.__genre = input('Жанр книги: ')
#         self.__author = input('Автор книги: ')
#         self.__price = input('Цена: ')
#
#     def display(self):
#         print(f"Название книги: {self.__name} Год выпуска: {self.__year}\n"
#               f"Издатель: {self.__publisher} Жанр книги: {self.__genre}\n"
#               f"Автор книги: {self.__author} Цена: {self.__price}")
#
# book1=Book()
# book1.input_data()
# book1.display()
#
#
# class Stadium:
#     def __init__(self, name="", year="", country="", city="", capacity=""):
#         self.__name=name
#         self.__year=year
#         self.__country=country
#         self.__city=city
#         self.__capacity=capacity
#
#     def input_data(self):
#         self.__name = input('Название стадиона: ')
#         self.__year = input('Год постройки: ')
#         self.__country = input('Страна: ')
#         self.__city = input('Город: ')
#         self.__capacity = input('Вместимость: ')
#
#     def display(self):
#         print(f"Название стадиона: {self.__name} Год постройки: {self.__year}\n"
#               f"Страна: {self.__country} Город: {self.__city}\n"
#               f"Вместимость: {self.__capacity}")
#
# stadium1=Stadium()
# stadium1.input_data()
# stadium1.display()


class MainClass:
    def __init__(self, text):
        self.text_field = text
        print(f"MainClass: создано с текстом '{self.text_field}'")

    def set_value(self, text=None):
        if text is None:
            self.text_field = "Значение по умолчанию"
            print("MainClass: Полю присвоено значение по умолчанию")
        else:
            self.text_field = text
            print(f"MainClass: Полю присвоено значение '{self.text_field}'")


class ChildClass(MainClass):
    def __init__(self, text, number):
        super().__init__(text)
        self.number_field = number
        print(f"ChildClass: добавлено числовое поле {self.number_field}")

obj_main = MainClass("Начальный текст")
obj_main.set_value()
obj_main.set_value("Новый текст")

obj_child = ChildClass("Текст потомка", 42)
print(f"Данные потомка: {obj_child.text_field}, {obj_child.number_field}")