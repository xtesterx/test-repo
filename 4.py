#Задача 4. Магические методы (средне)
#Создайте класс Book с атрибутами: title, author, pages.
#Реализуйте магические методы:
#str — возвращает "{title} by {author}".
#len — возвращает количество страниц.
#eq — две книги считаются равными, если у них одинаковые название и автор (страницы не важны).
#lt (меньше) — сравнивает книги по количеству страниц (позволяет сортировать).
#Проверка:
#Создайте три книги, сравните их на равенство, отсортируйте список книг по страницам (используйте sorted()), выведите каждую через print().

class Book():
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        print(f"{self.title} by {self.author}")
    
    def __len__(self):
        print(f"Кол-во страниц: {self.pages}")
        
    def __lt__(self, other: Item) -> bool:
        return self.pages < other.pages
    
    def __eq__(self, other: Item) -> bool:
        if self.title == other.title and self.pages == other.pages:
            print("две книги считаются равными")
            return True
        else:
            print("две книги не считаются равными")
            return False
    
one = Book("Война и мир", "Игрок", 666)
two = Book("Война и мир", "Игрок", 666)
three = Book("Как выжить на заводе", "Погиб", 900)
print(one==two)
print(one==three)
print(three<one)