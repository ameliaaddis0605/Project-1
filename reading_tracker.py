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

  print("\nCurrent Book List")
        print("-----------------")

        for i, book in enumerate(self.books, start=1):
            print(f"{i}. {book.name}")
            print("Total Pages:", book.pages)
            print("Status:", book.status)

            if book.status == "unfinished":
                print("Pages Left:", book.get_pages_left())
                print("Last Page Read:", book.last_page)
            else:
                print("Total Hours:", book.hours)

            print(f"Progress: {book.get_progress():.1f}%")
            print()

      def get_book(self, index):
        """Retrieve a book from the collection."""
        if index < 0 or index >= len(self.books):
            raise IndexError("Invalid book selection.")

        return self.books[index]
          
      def remove_book(self, index):
        """Remove a selected book."""
        self.get_book(index)
        return self.books.pop(index)
          
      def get_statistics(self):
        """Calculate statistics for the book collection."""
        finished = 0
        unfinished = 0
        total_hours = 0
        pages_read = 0

        for book in self.books:
            pages_read += book.last_page

            if book.status == "finished":
                finished += 1
                total_hours += book.hours
            else:
                unfinished += 1

        return {
            "total_books": len(self.books),
            "finished": finished,
            "unfinished": unfinished,
            "total_hours": total_hours,
            "pages_read": pages_read
        }
