#Задача 7 (дополнительная, на полиморфизм). Утиная типизация
#Создайте три класса: Airplane, Bird, Superman. У каждого должен быть метод fly(), который возвращает строку с описанием полёта (например, "Airplane flies with engines").
#Напишите функцию start_flying(objects), которая принимает список любых объектов и вызывает у каждого fly(). Не используйте наследование — покажите duck typing.
#Проверка:
#Создайте список из одного самолёта, одной птицы и одного супермена. Передайте в функцию.

class Airplane():    
        def fly(self):
            print("Самолёт летит с помощью топлива")
      
class Bird():
        def fly(self):
            print("Птица летит с помощью крыльев")
    
class Superman():    
    def fly(self):
        print("Супермен летит с помощью обогощения урана")
    
def start_flying(objects):
    for object in objects:
        object.fly()

a = Airplane()
b = Bird()
s = Superman()    
list = [a,b,s]    
start_flying(list)