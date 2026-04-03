#Задача 2. Инкапсуляция и свойства (средне)
#Создайте класс BankAccount, который хранит:
#Приватный атрибут __balance (баланс, начальное значение 0).
#Приватный атрибут __owner (владелец счета, задаётся при создании).
#Методы deposit(amount) — пополнение (только положительная сумма).
#Метод withdraw(amount) — снятие (нельзя снять больше баланса).
#Геттер get_balance() для получения баланса.
#Свойство (@property) owner для получения имени владельца (только чтение).


class BankAccount():
    def __init__(self, owner, balance):
        self.__owner = owner
        self.__balance = balance
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Нельзя снять больше чем у тебя есть")
            
    def get_balance(self):
       print('Привет мир', self.__balance)
    
    def owner(self):
        return self.__owner
    
    def balance(self, value):
        if value > 0:
            self.__balance = value
        else:
            print("Нельзя выдать отрицательное кол-во денег")
    
    def get_owner(self):
        return self.__owner
    
ivan = BankAccount("Бро", 0)
ivan.deposit(1000)
ivan.withdraw(300)
ivan.get_balance()