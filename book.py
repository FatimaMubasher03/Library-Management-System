class Book:
    def __init__(self, id, title, author, genre, year, is_issued=False):
        self.id = id
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.is_issued = is_issued

    def __str__(self):
        status = "Issued" if self.is_issued else "Available"
        return f"[{self.id}] {self.title} by {self.author} ({self.genre}, {self.year}) - {status}"
