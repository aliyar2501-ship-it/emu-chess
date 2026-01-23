# class C:
#     def foo(self):
#         print('foo')
# c=C()
# c.foo()
#
#
# class BaseC:
#     def bar(self):
#         print('bar')
# class C(BaseC):
#     def foo(self):
#         print('foo')
#
# c=C()
# c.foo()
# c.bar()


# class Shape:
#     def describe(self):
#         print("Класс: {}".format(self.__class__.__name__))
# from math import pi
#
# class Circle(Shape):
#     def __init__ (self, radius):
#         self.r = radius
#     def area(self):
#         return pi * self.r ** 2
#     def square(self):
#         side = pi ** 0.5 * self.r
#         return Rectangle(side, side)
#
# class Rectangle(Shape):
#     def __init__ (self, a, b):
#         self.a=a
#         self.b = b
#     def area(self):
#         return self.a * self.b

# shape=Shape()
# shape.describe()
#
# circle = Circle(1)
# circle.describe()
#
# rectangle = Rectangle(1, 2)
# rectangle.describe()


# circle=Circle(1)
# square=circle.square()
# print("Площадь круга: {}".format(circle.area()))
# print("Площадь квадрата: {}".format(square.area()))
# print("Радиус круга: {}".format(circle.r))
# print("Длина стороны квадрата: {}".format(square.a))


from math import pi

class Shape:
    def describe(self):
        print("Класс: {}\nПериметр: {}\nПлощадь: {}".format( self.__class__.__name__, self.perimeter(), self.area()))

    def area(self): return None

    def perimeter(self): return None


class Circle(Shape):
    def __init__ (self, radius):
        self.r = radius
    def area(self):
        return pi * self.r ** 2
    def perimeter(self):
        return 2 * pi * self.r

class Rectangle(Shape):
    def __init__ (self, a, b):
        self.a = a
        self.b = b
    def area(self):
        return self.a * self.b
    def perimeter(self):
        return 2 * (self.a + self.b)

class RegularPolygon:
    def __init__ (self, side, n):
        self.side = side
        self.n = n
    def inscribed_circle_radius(self):
        return self.side / (2 * tan(pi / self.n))

class Square(Rectangle, RegularPolygon):
    def __init__(self, a):
        print('Создаём квадрат')
        super().__init__(a, a)
        RegularPolygon.__init__(self, a, 4)


from math import tan, pi

s = Square(5)
s.describe()
print(s.inscribed_circle_radius())


# sq=Square(2)
# print(sq.area())
# print(sq.perimeter())
# print(sq.a)

# sq = Square(3)
# sq.describe()

# shape=Shape()
# circle=Circle(5)
# rectangle=Rectangle(3, 4)
# square=Square(5)
#
# shape.describe()
# rectangle.describe()
# square.describe()
# circle.describe()
