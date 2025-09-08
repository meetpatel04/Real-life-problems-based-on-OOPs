class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def __repr__(self):
        status = "Available" if self.is_available else "Borrowed"
        return f"{self.title} by {self.author}, ({status})"
class library:
    def __init__(self):
        self.books=[]
    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title and book.is_available:
                book.is_available = False
                return f"You borrowed '{title}' "
        return f" '{title}' not available"
    
    def return_book(self, title):
        for book in self.books:
            if book.title == title and not book.is_available:
                book.is_available = True
                return f"You return '{title}'"
        return f" ' {title}' was not borrowed"
    
lib = library()
lib.add_book(Book("Bhagawat", "vedvyas"))
lib.add_book(Book("Vidur Niti", "Vidur"))
lib.add_book(Book("Mahabharat", "vedvyas"))


print(lib.borrow_book("Bhagawat"))
print(lib.return_book("Bhagwat"))
print(lib.books)         

    