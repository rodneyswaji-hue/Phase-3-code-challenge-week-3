"""
author.py - Author class for Library OOP Challenge
"""

from typing import List, Optional

class Author:
    """Represents an author who can have many books."""

    _all_authors = []

    def __init__(self, name: str):
        if not name or not isinstance(name, str):
            raise
        ValueError("Author name must be a non-empty string.")
        self._name = name.strip()
        self._books: List['Book'] = []
        Author._all_authors.append(self)

    def __repr__(self):
        return f"Author(name='{self._name}')"

    @property
    def name(self) -> str:
        return self._name

    @property
    def books(self) -> List['Book']:
        """Return a copy of the author's book list (to avoid external mutation)."""
        return list(self._books)

    def _add_book(self, book: 'Book') -> None:
        """Internal: add a book to this author if not already present."""
        if book not in self._books:
            self._books.append(book)

    def book_count(self) -> int:
        return len(self._books)

    @classmethod
    def most_prolific(cls, authors: Optional[List['Author']] = None) -> Optional['Author']:
        """Return the author with the highest number of books.
        If authors is None, checks across all created authors."""
        candidates = authors if authors is not None else list(cls._all_authors)
        if not candidates:
            return None
        # stable: pick the first max if tie
        return max(candidates, key=lambda a: a.book_count())
