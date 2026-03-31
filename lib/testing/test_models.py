# test_models.py
from models import Author, Book, Contract

a1 = Author("J.K. Rowling")
b1 = Book("Harry Potter")
b2 = Book("The Shining")

a1.sign_contract(b1, "2026-01-01", 5000)

print(a1.books())           # [b1]
print(b1.authors())         # [a1]
print(a1.total_royalties()) # 5000