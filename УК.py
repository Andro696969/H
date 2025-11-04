class BankAccount:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{self.owner} поповнив/поповнила рахунок на {amount} грн. Баланс: {self.balance} грн.")
        else:
            print("Сума має бути більшою за нуль.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Недостатньо коштів.")
        elif amount <= 0:
            print("Невірна сума зняття.")
        else:
            self.balance -= amount
            print(f"{self.owner} зняв {amount} грн. Баланс: {self.balance} грн.")

    def __str__(self):
        return f"{self.owner} | Рахунок: {self.account_number} | Баланс: {self.balance} грн."


class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, owner, account_number, initial_balance=0):
        if account_number in self.accounts:
            print("Рахунок з таким номером вже існує.")
        else:
            new_account = BankAccount(owner, account_number, initial_balance)
            self.accounts[account_number] = new_account
            print(f"Створено рахунок {account_number} для {owner} з балансом {initial_balance} грн.")

    def get_account(self, account_number):
        return self.accounts.get(account_number, None)

    def transfer(self, from_acc_num, to_acc_num, amount):
        from_acc = self.get_account(from_acc_num)
        to_acc = self.get_account(to_acc_num)

        if not from_acc or not to_acc:
            print("Один з рахунків не знайдено.")
            return
        if amount <= 0:
            print("Сума переказу має бути більшою за нуль.")
            return
        if from_acc.balance < amount:
            print("Недостатньо коштів.")
            return

        from_acc.balance -= amount
        to_acc.balance += amount
        print(f"Переказано {amount} грн з {from_acc.owner} ({from_acc_num}) до {to_acc.owner} ({to_acc_num}).")


bank = Bank()
bank.create_account("Андрій", "12345", 1000)
bank.create_account("Марія", "67890", 500)

acc1 = bank.get_account("12345")
acc2 = bank.get_account("67890")

acc1.deposit(300)
acc2.deposit(200)

print(acc1)
print(acc2)