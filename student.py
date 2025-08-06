class Student:
    def __init__(self, name, student_id, password, issued_books=None):
        self.name = name
        self.student_id = student_id
        self.password = password
        self.issued_books = issued_books if issued_books is not None else []


    def __str__(self):
        return f"{self.student_id} - {self.name}"
