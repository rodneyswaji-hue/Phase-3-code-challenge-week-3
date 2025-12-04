"""
book.py - Book class for Library OOP Challenge
"""

from typing import List
from author import Author
from member import Member

class Book:
    """Represents a book with a title and an author. Tracks borrowers."""

    def __init__(self, title: str, author: Author):
        if not title or not isinstance(title, str):
            raise ValueError("Book title must be a non-empty string.")
        if not isinstance(author, Author):
            raise TypeError("author must be an Author instance.")
        self._title = title.strip()
        self._author = author
        self._borrowers: List[Member] = []
        self._borrow_count = 0
        # register with author
        author._add_book(self)

    def __repr__(self):
        return f"Book(title='{self._title}', author={self._author.name})"

    @property
    def title(self) -> str:
        return self._title

    @property
    def author(self) -> Author:
        return self._author

    @author.setter
    def author(self, new_author: Author):
        if not isinstance(new_author, Author):
            raise TypeError("author must be an Author instance.")
        # detach from previous author list and attach to new_author
        if self._author is not new_author:
            # remove from old author
            try:
                self._author._books.remove(self)
            except ValueError:
                pass
            self._author = new_author
            new_author._add_book(self)

    def borrowers(self):
        return list(self._borrowers)

    def borrow(self, member: Member) -> None:
        """Associate a Member as having borrowed this book. Updates borrow count."""
        if not isinstance(member, Member):
            raise TypeError("member must be a Member instance.")
        # allow multiple borrowings by same member (counts as multiple borrows)
        self._borrowers.append(member)
        self._borrow_count += 1
        # ensure member side is updated if not already recorded for this event
        if self not in member._borrowed_books:
            member._borrowed_books.append(self)

    def borrow_count(self) -> int:
        return self._borrow_count
