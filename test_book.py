"""
Program Name: Test Book
Author: Amelia Addis
Purpose: Tests the books 
Date Updated: December 19, 2026
"""


import pytest
from book import Book


def test_unfinished_book():
    """Test the remaining pages of an unfinished book."""
    book = Book("Example Book", 300, "unfinished", 0, 100)

    assert book.get_pages_left() == 200


def test_finished_book():
    """Test the remaining pages of a finished book."""
    book = Book("Example Book", 300, "finished", 5)

    assert book.get_pages_left() == 0
    assert book.last_page == 300


def test_reading_progress():
    """Test the reading completion percentage."""
    book = Book("Example Book", 200, "unfinished", 0, 100)

    assert book.get_progress() == 50


def test_update_progress():
    """Test updating the last page read."""
    book = Book("Example Book", 200, "unfinished", 0, 50)

    book.update_progress(150)

    assert book.last_page == 150
    assert book.get_pages_left() == 50


def test_complete_book():
    """Test marking a book as finished."""
    book = Book("Example Book", 200, "unfinished", 0, 100)

    book.update_progress(200, 5)

    assert book.status == "finished"
    assert book.hours == 5
    assert book.get_progress() == 100


def test_invalid_progress():
    """Test an invalid page number."""
    book = Book("Example Book", 200, "unfinished")

    with pytest.raises(ValueError):
        book.update_progress(250)
