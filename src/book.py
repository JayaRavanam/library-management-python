class Book:
    def __init__(self, title, author, isbn, genre, quantity):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.quantity = quantity

    def update_quantity(self, new_quantity):
        if new_quantity >= 0:
            self.quantity = new_quantity
        else:
            print("Quantity cannot be negative.")

    def is_available(self):
        return self.quantity > 0

    def __str__(self):
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | Genre: {self.genre} | Qty: {self.quantity}"
