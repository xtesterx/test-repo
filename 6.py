#Задача 6.
#Контекстный менеджер для файла (продвинутая)
#Напишите класс ManagedFile, который реализует контекстный менеджер (методы enter и __exit__) для работы с файлами.
#Конструктор принимает filename и mode (как в open).
#enter открывает файл и возвращает файловый объект.
#exit закрывает файл и печатает сообщение "File closed", а также обрабатывает возможные исключения (если было исключение — печатает его тип).
#Проверка:
#Используйте класс в блоке with для записи строки в файл. Убедитесь, что после выхода файл закрыт (можно попробовать прочитать вне блока — должна быть ошибка). Также продемонстрируйте, что исключение внутри блока не ломает закрытие файла.

class ManagedFile():
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
        
    def __enter__(self):
        self.file = open(f"{self.filename}", f"{self.mode}")
        print(f"Открыл файл для {self.mode}")
        return self.file
        
    def __exit__(self):
        self.file.close()
        print("File closed!")   
        

fileManager = ManagedFile("test.txt", "w")
file = fileManager.__enter__()
file.write(f"\ntest")
fileManager.__exit__()