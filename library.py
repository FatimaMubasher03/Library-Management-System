# library.py

from collections import deque
from book import Book
from student import Student
from utils.file_handler import load_json, save_json

class Library:
    def __init__(self):
        self.books = {}       # book_id: Book object
        self.students = {}    # student_id: Student object
        self.return_queue = deque()

        self.book_file = 'data/books.json'
        self.student_file = 'data/students.json'

        self.load_data()

    def load_data(self):
        book_data = load_json(self.book_file)
        for book_id, info in book_data.items():
            self.books[book_id] = Book(**info)

        student_data = load_json(self.student_file)
        for student_id, info in student_data.items():
            self.students[student_id] = Student(**info)

    def save_data(self):
        books_dict = {book.id: book.__dict__ for book in self.books.values()}
        students_dict = {stu.student_id: stu.__dict__ for stu in self.students.values()}
        save_json(self.book_file, books_dict)
        save_json(self.student_file, students_dict)

    def login_student(self, student_id, password):
        student = self.students.get(student_id)
        if student and student.password == password:
            return student
        return None

    def register_student(self, student):
        if student.student_id in self.students:
            return False
        self.students[student.student_id] = student
        self.save_data()
        return True

    def add_book(self, book):
        if book.id in self.books:
            return False
        self.books[book.id] = book
        self.save_data()
        return True

    def issue_book(self, book_id, student_id):
        book = self.books.get(book_id)
        student = self.students.get(student_id)
        if book and student and not book.is_issued:
            book.is_issued = True
            student.issued_books.append(book)
            self.save_data()
            return True
        return False

    def return_book(self, book_id, student_id):
        student = self.students.get(student_id)
        if not student:
            return False
        for book in student.issued_books:
            if book.id == book_id:
                book.is_issued = False
                student.issued_books.remove(book)
                self.return_queue.append(book)
                self.save_data()
                return True
        return False

    def get_all_books(self):
        return list(self.books.values())
