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


def display_menu():
    """Display the available menu options."""
    print("\nBook Reading Tracker")
    print("[-------------------]")
    print("1. Add a book")
    print("2. View all books")
    print("3. Exit")

def main():
    """Run the Book Reading Tracker."""
    tracker = ReadingTracker()

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_book(tracker)

        elif choice == "2":
            tracker.display_books()

        elif choice == "3":
            print("Thank you for using the Reading Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
