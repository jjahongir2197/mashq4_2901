class Client:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.credit = 0

    def take_credit(self, amount):
        self.credit += amount
        self.balance += amount

    def pay_credit(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.credit -= amount

    def info(self):
        return f"{self.name} | Balans: {self.balance} | Kredit: {self.credit}"


class Bank:
    def __init__(self):
        self.clients = []

    def add_client(self, c):
        self.clients.append(c)

    def show(self):
        for c in self.clients:
            print(c.info())


bank = Bank()

while True:
    print("\n1.Mijoz 2.Kredit 3.To‘lash 4.Hisobot 0.Exit")
    c = input(">>> ")

    if c == "1":
        bank.add_client(Client(input("Ism: "), int(input("Balans: "))))
    elif c == "2":
        bank.clients[int(input("Index: "))].take_credit(int(input("Summa: ")))
    elif c == "3":
        bank.clients[int(input("Index: "))].pay_credit(int(input("Summa: ")))
    elif c == "4":
        bank.show()
    elif c == "0":
        break
