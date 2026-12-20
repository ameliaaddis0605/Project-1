"""
Program Name: test storage
Author: Amelia Addis
Purpose: tests storage file 
Date Updated: December 19, 2026
"""

import pytest
from book import Book
from storage import save_books, load_books


def test_save_and_load_books(tmp_path):
    """Test saving and retrieving book information."""
    filename = tmp_path / "test_books.json"

    books = [
        Book("Example Book", 200, "unfinished", 0, 100)
    ]

    assert save_books(books, filename)

    loaded_books = load_books(filename)

    assert len(loaded_books) == 1
    assert loaded_books[0].name == "Example Book"
    assert loaded_books[0].pages == 200
    assert loaded_books[0].last_page == 100


def test_missing_file(tmp_path):
    """Test loading a nonexistent file."""
    filename = tmp_path / "missing.json"

    assert load_books(filename) == []


def test_invalid_json(tmp_path):
    """Test loading an invalid JSON file."""
    filename = tmp_path / "invalid.json"
    filename.write_text("Invalid JSON")

    with pytest.raises(ValueError):
        load_books(filename)
