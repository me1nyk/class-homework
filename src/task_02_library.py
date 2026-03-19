class Book:
    total_books = 0
    default_genre = "Unknown"

    def __init__(self, title, author, year, genre=None):
        self.title = title
        self.author = author
        self.year = int(year)

        if genre is None:
            self.genre = Book.default_genre
        else:
            self.genre = genre


        Book.total_books += 1

    @classmethod
    def from_string(cls, book_string):
        title, author, year = book_string.split(",")

        return cls(title, author, year)

    @classmethod
    def get_total(cls):
        return cls.total_books

    @classmethod
    def set_default_genre(cls, genre):
        cls.default_genre = genre

    def __str__(self):
        return f"{self.title} by {self.author} ({self.year}) [{self.genre}]"