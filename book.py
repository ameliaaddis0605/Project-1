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
