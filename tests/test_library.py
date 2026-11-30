
import unittest
from library import Library
from resources import Book, DigitalResource


class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.library.add_member("M01", "Rahul")
        self.library.add_book("B01", "Python Basics")

    def test_add_member(self):
        self.assertEqual(len(self.library.members), 1)

    def test_add_book(self):
        self.assertEqual(len(self.library.resources), 1)

    def test_duplicate_member(self):
        self.library.add_member("M01", "Amit")
        self.assertEqual(len(self.library.members), 1)

    def test_issue_resource(self):
        self.library.issue_resource("M01", "B01")
        self.assertEqual(len(self.library.loans), 1)

    def test_duplicate_issue(self):
        self.library.issue_resource("M01", "B01")
        self.library.issue_resource("M01", "B01")
        self.assertEqual(len(self.library.loans), 1)

    def test_return_resource(self):
        self.library.issue_resource("M01", "B01")
        self.library.return_resource("B01", 2)
        self.assertTrue(self.library.loans[0].returned)

    def test_invalid_member(self):
        self.library.issue_resource("M99", "B01")
        self.assertEqual(len(self.library.loans), 0)

    def test_negative_overdue_days(self):
        self.library.issue_resource("M01", "B01")
        self.library.return_resource("B01", -2)
        self.assertFalse(self.library.loans[0].returned)

    def test_polymorphism(self):
        book = Book("B02", "Python")
        digital = DigitalResource("D01", "E-book")

        self.assertEqual(book.loan_period(), 14)
        self.assertEqual(digital.loan_period(), 7)
        self.assertEqual(book.calculate_fine(2), 4)
        self.assertEqual(digital.calculate_fine(2), 2)


if __name__ == "__main__":
    unittest.main()
