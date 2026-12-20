"""
Program Name: Reading Tracker
Author: Amelia Addis
Purpose: This file is where the books are managed. 
Date Updated: December 19, 2026
"""


class ReadingTracker:
    """Manage the collection of books."""

    def __init__(self):
        self.books = []

    def add_book(self, book):
        """Add a book to the collection."""
        self.books.append(book)

    def display_books(self):
        """Display all books and their information."""
        if not self.books:
            print("No books have been added.")
            return
