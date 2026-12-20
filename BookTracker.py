"""
Program Name: Book Tracker
Author: Amelia Addis
Purpose: This file is where the main book tracker is called together
Date Updated: December 19, 2026
"""



from book import Book
from reading_tracker import ReadingTracker


def add_book(tracker):
    """Collect information about a new book."""
    name = input("What is the name of the book? ")
    pages = int(input("How many total pages? "))
    status = input(
        "Have you finished this book? (finished/unfinished) "
    ).lower()

    hours = 0
    last_page = 0
)

   if status == "finished":
        hours = float(input(
            "How many hours did it take to finish? "
        ))

    elif status == "unfinished":
        last_page = int(input(
            "What page number did you leave off on? "
        ))

    else:
        print("Invalid reading status.")
        return

    book = Book(name, pages, status, hours, last_page)
    tracker.add_book(book)

    print("Book successfully added!")


def main():
    """Run the Book Reading Tracker."""
    tracker = ReadingTracker()

    print("Book Reading Tracker")
    print("[-------------------]")
    print("Track the books you read using this program!")

    choice = input("Would you like to add a book? (yes/no) ")

    while choice.lower() == "yes":
        add_book(tracker)

        choice = input(
            "Would you like to add another book? (yes/no) "
        )

    tracker.display_books()


if __name__ == "__main__":
    main()
