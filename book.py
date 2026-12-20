"""
Program Name: Book
Author: Amelia Addis
Purpose: This file is where the books are represented
Date Updated: December 19, 2026
"""




class Book:
    """Represent a book in the reading tracker."""

    def __init__(self, name, pages, status,
                 hours=0, last_page=0):
        self.name = name
        self.pages = pages
        self.status = status
        self.hours = hours
        self.last_page = last_page

        if self.status == "finished":
            self.last_page = self.pages

    def get_pages_left(self):
        """Calculate the remaining pages."""
        return self.pages - self.last_page

    def get_progress(self):
        """Calculate the reading completion percentage."""
        return (self.last_page / self.pages) * 100

def update_progress(self, last_page, hours=0):
        """Update the current reading progress."""
        if last_page < 0 or last_page > self.pages:
            raise ValueError("Invalid page number.")

        self.last_page = last_page

        if self.last_page == self.pages:
            self.status = "finished"
            self.hours = hours
        else:
            self.status = "unfinished"
            self.hours = 0
 def to_dict(self):
        """Convert book information into a dictionary."""
        return {
            "name": self.name,
            "pages": self.pages,
            "status": self.status,
            "hours": self.hours,
            "last_page": self.last_page
        }
