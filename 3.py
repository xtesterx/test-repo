#Задача 3. Наследование: животные (средне)
#Создайте базовый класс Animal с:
#Атрибутом name.
#Методом make_sound() — возвращает строку "Some sound".
#Создайте два дочерних класса:
#Dog — переопределяет make_sound() на "Woof!", добавляет метод fetch() (печатает "{name} fetches the ball").
#Cat — переопределяет make_sound() на "Meow!", добавляет метод scratch() (печатает "{name} scratches the sofa").
#Проверка:
#Создайте список из собаки и кошки, в цикле вызовите make_sound() для каждого. Покажите полиморфизм. Также вызовите специфические методы.

class Animal():
    def __init__(self, name):
        self.name = name
    
    def make_sound(self):
        return "Some sound"
    
class Dog(Animal):
    def make_sound(self):
        return "Woof!"

    def fetch(self):
        print(f"{self.name} fetches the ball")
        
class Cat(Animal):
    def make_sound(self):
        return "Meow!"
    
    def scratch(self):
        print(f"{self.name} scratches the sofa")
        
dog = Dog("Бульдог")
cat = Cat("Стандартный кот")
a = [dog, cat]
for a in a:
    print(a.make_sound())
    
dog.fetch()
cat.scratch()