class BankAccount:
    def __init__(self, owner, balance):
        self.__owner = owner      # приватное имя владельца
        self.__balance = balance  # приватный баланс

    # ----- ГЕТТЕР для владельца -----
    def get_owner(self):
        return self.__owner

    # ----- ГЕТТЕР для баланса -----
    def get_balance(self):
        return self.__balance

    # ----- СЕТТЕР для баланса -----
    def set_balance(self, amount):
        if self.__balance + amount < 0:
            print(" Ошибка: недостаточно средств!")
        else:
            self.__balance += amount
            print(f" Баланс успешно обновлён. Новый баланс: {self.__balance}")

acc = BankAccount("Ares", 1000)

print("👤 Владелец:", acc.get_owner())
print("💰 Баланс:", acc.get_balance())

acc.set_balance(500)    # пополнение
acc.set_balance(-200)   # снятие
acc.set_balance(-2000)