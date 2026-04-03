#Задача 5. Абстрактный класс и статические методы (сложнее)
#Используя модуль abc, создайте абстрактный класс Shape с:
#Абстрактным методом area().
#Абстрактным методом perimeter().
#Реализуйте два конкретных класса:
#Rectangle (принимает ширину и высоту).
#Circle (принимает радиус, число π = 3.14159).
#Добавьте в класс Shape статический метод is_valid_shape(obj), который возвращает True, если у объекта есть методы area и perimeter (проверка через hasattr).
#Проверка:
#Создайте прямоугольник и круг, вычислите их площадь и периметр. Проверьте через статический метод, является ли объект допустимой фигурой. Покажите, что для обычного числа (например, 5) метод вернёт False.

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area():
        pass
    
    def permeter():
        pass
    
    @staticmethod
    def is_valid_shape(obj):
        if hasattr(obj, "area") and hasattr(obj, "perimetr"):
            return True
        else:
            return False
    
    
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
    def permeter(self):
        return self.width*2 + self.height*2
    
    def area():
        pass    

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        
    def area(self):
        return self.radius * 3.14159
        

rectange = Rectangle(50, 90)
circle = Circle(50)
print(rectange.permeter())
print(circle.area())