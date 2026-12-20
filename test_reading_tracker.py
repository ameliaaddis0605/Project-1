"""
Program Name: Test reading tracker
Author: Amelia Addis
Purpose: tests the reading tracker 
Date Updated: December 19, 2026
"""



import pytest
from book import Book
from reading_tracker import ReadingTracker


def test_add_book():
    """Test adding a book to the tracker."""
    tracker = ReadingTracker()
    book = Book("Example Book", 200, "unfinished")

    tracker.add_book(book)

    assert len(tracker.books) == 1
    assert tracker.books[0].name == "Example Book"


def test_remove_book():
    """Test removing a book from the tracker."""
    tracker = ReadingTracker()
    book = Book("Example Book", 200, "unfinished")

    tracker.add_book(book)
    tracker.remove_book(0)

    assert len(tracker.books) == 0


def test_get_book():
    """Test retrieving a book."""
    tracker = ReadingTracker()
    book = Book("Example Book", 200, "unfinished")

    tracker.add_book(book)

    assert tracker.get_book(0) == book


def test_invalid_book_selection():
    """Test retrieving a nonexistent book."""
    tracker = ReadingTracker()

    with pytest.raises(IndexError):
        tracker.get_book(0)


def test_statistics():
    """Test the reading statistics calculations."""
    tracker = ReadingTracker()

    tracker.add_book(
        Book("Book One", 200, "finished", 5)
    )

    tracker.add_book(
        Book("Book Two", 300, "unfinished", 0, 100)
    )

    stats = tracker.get_statistics()

    assert stats["total_books"] == 2
    assert stats["finished"] == 1
    assert stats["unfinished"] == 1
    assert stats["total_hours"] == 5
    assert stats["pages_read"] == 300
