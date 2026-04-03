#Задача 1. Базовый класс «Студент» (легко)
#Создайте класс Student, который имеет:

#Атрибуты: name (имя), grade (оценка — число от 1 до 5).

#Метод init для инициализации.

#Метод is_passed() — возвращает True, если оценка >= 3, иначе False.

#Метод info() — выводит строку вида: "Студент: Иван, оценка: 4".

#Проверка:
#Создайте двух студентов с разными оценками, вызовите для них is_passed() и info().

class Student():
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
    
    def isPassed(self):
        if self.grade >= 3:
            return True
        else:
            return False
        
    def info(self):
        print("Студент " + self.name + ", оценка: " + str(self.grade))
        

student1 = Student("Игрок", 5)
student2 = Student("Мертвец", 1)

student1.info()
student2.info()