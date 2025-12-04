"""
member.py - Member class for Library OOP Challenge
"""

from typing import List, Optional, Dict
from author import Author
from book import Book

class Member:
    """Represents a library member who can borrow many books."""

    def __init__(self, name: str):
        if not name or not isinstance(name, str):
            raise ValueError("Member name must be a non-empty string.")
        self._name = name.strip()
        self._borrowed_books: List[Book] = []

    def __repr__(self):
        return f"Member(name='{self._name}')"

    @property
    def name(self) -> str:
        return self._name

    def borrowed_books(self) -> List[Book]:
        return list(self._borrowed_books)

    def borrow(self, book: Book) -> None:
        """Member borrows a book. This updates both member and book sides of the relationship."""
        if not isinstance(book, Book):
            raise TypeError("book must be a Book instance.")
        # Prevent duplicate entry in member's list for the same book
        if book not in self._borrowed_books:
            self._borrowed_books.append(book)
        # Let book.track the borrowing (it may add the member to its borrowers list)
        book.borrow(self)

    def favorite_author(self) -> Optional[Author]:
        """Return the author whose books this member has borrowed the most.
        If the member has not borrowed any books, returns None.
        In case of tie, returns the first author with the max count."""
        if not self._borrowed_books:
            return None
        counts: Dict[Author, int] = {}
        for b in self._borrowed_books:
            counts.setdefault(b.author, 0)
            counts[b.author] += 1
        # pick max
        most = max(counts.items(), key=lambda kv: kv[1])[0]
        return most
