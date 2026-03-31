# models.py

class Book:
    all_books = []

    def __init__(self, title):
        self.title = title
        Book.all_books.append(self)

    def contracts(self):
        """Return all contracts for this book"""
        return [c for c in Contract.all if c.book == self]

    def authors(self):
        """Return all authors for this book"""
        return [c.author for c in self.contracts()]


class Author:
    all_authors = []

    def __init__(self, name):
        self.name = name
        Author.all_authors.append(self)

    def contracts(self):
        """Return all contracts for this author"""
        return [c for c in Contract.all if c.author == self]

    def books(self):
        """Return all books for this author"""
        return [c.book for c in self.contracts()]

    def sign_contract(self, book, date, royalties):
        """Sign a new contract with a book"""
        return Contract(self, book, date, royalties)

    def total_royalties(self):
        """Sum of royalties for all contracts"""
        return sum(c.royalties for c in self.contracts())


class Contract:
    all = []

    def __init__(self, author, book, date, royalties):
        # Type validations
        if not isinstance(author, Author):
            raise TypeError("author must be an Author instance")
        if not isinstance(book, Book):
            raise TypeError("book must be a Book instance")
        if not isinstance(date, str):
            raise TypeError("date must be a string")
        if not isinstance(royalties, int):
            raise TypeError("royalties must be an integer")

        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties

        Contract.all.append(self)

    @classmethod
    def contracts_by_date(cls):
        """Return all contracts sorted by date"""
        return sorted(cls.all, key=lambda c: c.date)