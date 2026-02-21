class Book:
    def __init__(self, name, author, price):
        if isinstance(name, str) and len(name) > 0:
            self.name = name
        else: raise ValueError('Рядок імені не може бути пустим')
        if isinstance(author, str) and len(author) > 0:
            self.author = author
        else: raise ValueError('Рядок автора не має бути пустим')
        if price > 0:
            self.price = price
        else: raise ValueError('Ціна має бути більше нуля')

    def __str__(self):
        return f'Імя: {self.name}, Автор: {self.author}, Ціна: {self.price}'

class Library:
    def __init__(self):
        self.lib = []

    def add_book(self, book):
        if isinstance(book, Book):
            self.lib.append(book)

    def remove_book(self, title):
        res = [b for b in self.lib if title.name != b.name]
        return res
    
    def get_expensive_books(self, over_price):
        res_exp = [be for be in self.lib if be.price > over_price]
        return res_exp
    
    def get_average_price(self):
        res_sum = sum(s.price for s in self.lib)
        return res_sum


b1 = Book('X', 'gonwest', 20)
b2 = Book('Y', 'Charli', 30)
b3 = Book('Z', 'Tom', 50)
l1 = Library()

l1.add_book(b1)
l1.add_book(b2)
l1.add_book(b3)

print(l1.get_average_price())