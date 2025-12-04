"""
main.py - Demonstration script for the Library OOP Challenge
Run this file to see a short demo of the classes and their relationships.
"""

from author import Author
from book import Book
from member import Member

def demo():
    # Create authors
    a1 = Author("Jane Austen")
    a2 = Author("Isaac Asimov")
    a3 = Author("Octavia Butler")

    # Create books (associates with authors automatically)
    b1 = Book("Pride and Prejudice", a1)
    b2 = Book("Emma", a1)
    b3 = Book("Foundation", a2)
    b4 = Book("I, Robot", a2)
    b5 = Book("Kindred", a3)

    # Create members
    m1 = Member("Alice")
    m2 = Member("Bob")

    # Borrowing events
    m1.borrow(b1)
    m1.borrow(b3)
    m1.borrow(b1)  # second attempt: book.borrow will still register a borrow event
    m2.borrow(b3)
    m2.borrow(b4)
    m2.borrow(b5)

    # Outputs
    print("Authors and book counts:")
    for a in [a1, a2, a3]:
        print(f"  {a.name}: {a.book_count()} books -> {[b.title for b in a.books]}")

    print('\nBook borrowers and borrow counts:')
    for b in [b1, b2, b3, b4, b5]:
        print(f"  {b.title}: borrowers={ [mb.name for mb in b.borrowers()] }, total borrows={b.borrow_count()}")

    print('\nMembers and their borrowed books:')
    for m in [m1, m2]:
        print(f"  {m.name}: { [b.title for b in m.borrowed_books()] }, favorite_author={m.favorite_author().name if m.favorite_author() else None}")

    print('\nMost prolific author among all created:')
    print(Author.most_prolific().name)

if __name__ == '__main__':
    demo()
