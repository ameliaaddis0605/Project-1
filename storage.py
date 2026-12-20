import json
from book import Book


def save_books(books, filename="books.json"):
    """Save book information to a JSON file."""
    try:
        data = []

        for book in books:
            data.append(book.to_dict())

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

        return True

    except OSError:
        print("Unable to save book information.")
        return False


def load_books(filename="books.json"):
    """Load previously saved book information."""
    try:
        with open(filename, "r") as file:
            data = json.load(file)

        books = []

        for item in data:
            book = Book(
                item["name"],
                item["pages"],
                item["status"],
                item["hours"],
                item["last_page"]
            )

            books.append(book)

        return books

    except FileNotFoundError:
        return []

    except (json.JSONDecodeError, KeyError, TypeError, OSError):
        print("Unable to load saved book information.")
        raise
