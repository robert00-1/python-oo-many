# lib/many_to_many.py

class Book:
    def __init__(self, title: str):
        self.title = title
        self._contracts = []

    def contracts(self):
        return self._contracts

    def authors(self):
        return [c.author for c in self._contracts]


class Author:
    def __init__(self, name: str):
        self.name = name
        self._contracts = []

    def contracts(self):
        return self._contracts

    def books(self):
        return [c.book for c in self._contracts]

    def sign_contract(self, book, date: str, royalties: int):
        contract = Contract(self, book, date, royalties)
        return contract

    def total_royalties(self):
        return sum(c.royalties for c in self._contracts)


class Contract:
    all = []

    def __init__(self, author, book, date: str, royalties: int):
        if not isinstance(author, Author):
            raise TypeError("author must be an Author instance")
        if not isinstance(book, Book):
            raise TypeError("book must be a Book instance")
        if not isinstance(date, str):
            raise TypeError("date must be a string")
        if not isinstance(royalties, int):
            raise TypeError("royalties must be an int")

        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties

        # Register the contract with author and book
        author._contracts.append(self)
        book._contracts.append(self)

        # Add to global contract list
        Contract.all.append(self)

    @classmethod
    def contracts_by_date(cls, date_str):
        return [c for c in cls.all if c.date == date_str]