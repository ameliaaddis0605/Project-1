"""
Program Name: Book Tracker
Author: Amelia Addis
Purpose: This file is where the main book tracker is called together
Date Updated: December 19, 2026
"""


from storage import save_books, load_books
from book import Book
from reading_tracker import ReadingTracker

def get_integer(prompt, minimum=0, maximum=None):
    """Collect and validate an integer input."""
    while True:
        try:
            number = int(input(prompt))

            if number < minimum:
                print(f"Number must be at least {minimum}.")

            elif maximum is not None and number > maximum:
                print(f"Number cannot exceed {maximum}.")

            else:
                return number

        except ValueError:
            print("Please enter a valid whole number.")


def get_hours():
    """Collect and validate reading hours."""
    while True:
        try:
            hours = float(input("How many hours did it take? "))

            if hours >= 0 and hours < float("inf"):
                return hours

            print("Please enter valid nonnegative hours.")

        except ValueError:
            print("Please enter a valid number.")


def add_book(tracker):
    """Collect and validate information about a book."""
    name = input("What is the name of the book? ").strip()

    while not name:
        print("Book name cannot be empty.")
        name = input("Enter the book name: ").strip()

    pages = get_integer("How many total pages? ", 1)

    status = input(
        "Have you finished this book? (finished/unfinished) "
    ).strip().lower()

    while status not in ["finished", "unfinished"]:
        print("Invalid reading status.")
        status = input(
            "Enter finished or unfinished: "
        ).strip().lower()

    hours = 0
    last_page = 0

    if status == "finished":
        hours = get_hours()

    else:
        last_page = get_integer(
            "What page number did you leave off on? ",
            0, pages - 1
        )

    book = Book(name, pages, status, hours, last_page)
    tracker.add_book(book)

    print("Book successfully added!")


def display_menu():
    """Display the available menu options."""
    print("\nBook Reading Tracker")
    print("[-------------------]")
    print("1. Add a book")
    print("2. View all books")
    print("3. Update reading progress")
    print("4. Remove a book")
    print("5. View reading statistics")
    print("6. Exit")
    
def update_book(tracker):
    """Allow the user to update a book's progress."""
    if not tracker.books:
        print("There are no books to update.")
        return

    tracker.display_books()

    number = get_integer(
        "Which book would you like to update? ",
        1, len(tracker.books)
    )

    book = tracker.get_book(number - 1)

    last_page = get_integer(
        "Enter your current page number: ",
        0, book.pages
    )

    hours = 0

    if last_page == book.pages:
        hours = get_hours()

    book.update_progress(last_page, hours)

    print("Reading progress successfully updated!")

def remove_book(tracker):
     """Allow the user to remove a book."""
     if not tracker.books:
        print("There are no books to remove.")
        return

     tracker.display_books()

     number = get_integer(
        "Which book would you like to remove? ",
        1, len(tracker.books)
    )

     book = tracker.remove_book(number - 1)

     print(f"{book.name} has been removed.")
     
def display_statistics(tracker):
      """Display the user's reading statistics."""
      stats = tracker.get_statistics()

      print("\nReading Statistics")
      print("------------------")
      print("Total Books:", stats["total_books"])
      print("Finished Books:", stats["finished"])
      print("Unfinished Books:", stats["unfinished"])
      print("Total Reading Hours:", stats["total_hours"])
      print("Total Pages Read:", stats["pages_read"])


def main():
    """Run the Book Reading Tracker."""
    tracker = ReadingTracker()

    try:
        tracker.books = load_books()
    except (ValueError, KeyError, TypeError, OSError):
        print("Program closed to protect existing saved data.")
        return

    print("Welcome to the Book Reading Tracker!")

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_book(tracker)

        elif choice == "2":
            tracker.display_books()

        elif choice == "3":
            update_book(tracker)

        elif choice == "4":
            remove_book(tracker)

        elif choice == "5":
            display_statistics(tracker)

        elif choice == "6":
            if save_books(tracker.books):
                print("Your books have been saved!")
                print("Thank you for using the Reading Tracker!")
                break

        else:
            print("Invalid choice. Please try again.")

            

if __name__ == "__main__":
    main()
