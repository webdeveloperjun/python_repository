class Book:
    def __init__(self, name, author, price, quantity):
        if isinstance(name, str) and len(name) > 0:
            self.name = name
        else: raise ValueError('Рядок імені не може бути пустим')
        if isinstance(author, str) and len(author) > 0:
            self.author = author
        else: raise ValueError('Рядок автора не має бути пустим')
        if price > 0:
            self.price = price
        else: raise ValueError('Ціна має бути більше нуля')
        if isinstance(quantity, int) and quantity >= 0:
            self.quantity = quantity
        else: raise ValueError('Кільькість має бути більше нуля')           
        self.is_available = True

    def __repr__(self):
        return self.__str__()

    def __str__(self):
        return f'Імя: {self.name}, Автор: {self.author}, Ціна: {self.price}'

class User:
    def __init__(self, name, balance):
        if isinstance(name, str) and len(name) > 0:
            self.name = name
        else: raise ValueError('Рядок імені не може бути пустим')
        if isinstance(balance, (int, float)) and balance >= 0:
            self.balance = balance
        else: raise ValueError('Баланс не мое бути менше 0')
        self.books = []

    def __str__(self):
        return f'Ваш список книг: {self.books}\nВаш баланс: {self.balance}'

    def deposit(self, amount):
        if isinstance(amount, (float, int)) and amount > 0:
            self.balance += amount
        else: raise ValueError('Сума поповнення повина бути більше 0')
    
    def buy_book(self, book):
        if book.quantity > 0: pass
        else:
            book.is_avaible = False    
            raise ValueError('Книги немає в наявності')
        if book.price > self.balance:
            raise ValueError('Недостатньо грошей на балансі')
        self.balance -= book.price
        self.books.append(book)
        

class OnlineLibrary:
    def __init__(self):
        self.lib = []
        self.users = []
        self.total_income = 0
        
    def add_book(self, book):
        if isinstance(book, Book):
            self.lib.append(book)

    def add_user(self, user_obj):
        if isinstance(user_obj, User):
            self.users.append(user_obj)

    def get_available_books(self):
        ava_book = {o.name: o.quantity for o in self.lib if o.quantity > 0}
        return ava_book
    

    def remove_book(self, title):
        self.lib = [b for b in self.lib if b.name != title]

    
    def get_expensive_books(self, over_price):
        res_exp = [be for be in self.lib if be.price > over_price]
        return res_exp
    
    def get_average_price(self):
        res_sum = sum(s.price for s in self.lib)
        return res_sum / len(self.lib)
    
    def get_rich_users(self, amount):
        if isinstance(amount, (int, float)):
            rich_us = [u for u in self.users if u.balance > amount]
            return rich_us        

    def find_book(self, name):
        for b in self.lib:
            if b.name == name:
                return b
        return None

    def purchase(self, user, title):
        for b in self.lib:
            if  b.name == title and b.quantity > 0 and user.balance > b.price:
                user.balance -= b.price
                b.quantity -= 1
                user.books.append(title)
                self.total_income += b.price
        return self.total_income

b1 = Book('X', 'gonwest', 20, 3)
b2 = Book('Y', 'Charli', 30, 10)
b3 = Book('Z', 'Tom', 50, 1)
l1 = OnlineLibrary()
u1 = User('Bob', 200)
u2 = User('Den', 100)
u3 = User('Carl', 50)

l1.add_book(b1)
l1.add_book(b2)
l1.add_book(b3)

l1.add_user(u1)
l1.add_user(u2)
l1.add_user(u3)


print(l1.purchase(u1, 'X'))
# u1.buy_book(b1)
# print(u1)