
# ==========================================
# BOOK CLASS
# ==========================================

class Book:
    # Class attributes
    library_name = "Tech Digital Library"
    late_fee_per_day = 20
    total_books = 0
    borrowing_period = 14

    def __init__(self, book_id, title, author, category, total_copies):
        """Initialize a valid book object."""

        if total_copies < 0:
            raise ValueError("Book copies cannot be negative")

        # Instance attributes
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.total_copies = total_copies
        self.available_copies = total_copies

        # Count successfully created book objects
        Book.total_books += 1

    def display_info(self):
        """Return formatted book information."""

        return (
            f"Book ID: {self.book_id}\n"
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Category: {self.category}\n"
            f"Total copies: {self.total_copies}\n"
            f"Available copies: {self.available_copies}\n"
            f"Borrowed copies: {self.get_borrowed_copies()}\n"
            f"Available: {self.is_available()}\n"
        )

    def is_available(self):
        """Check whether at least one copy is available."""

        return self.available_copies > 0

    def borrow_book(self, quantity=1):
        """Borrow the specified number of available copies."""

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        if quantity > self.available_copies:
            raise ValueError("Not enough available copies")

        self.available_copies -= quantity

    def return_book(self, quantity=1):
        """Return previously borrowed copies."""

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        if quantity > self.get_borrowed_copies():
            raise ValueError("Cannot return more copies than borrowed")

        self.available_copies += quantity

    def calculate_late_fee(self, days_borrowed):
        """Calculate the late fee for overdue books."""

        if days_borrowed < 0:
            raise ValueError("Days borrowed cannot be negative")

        overdue_days = max(0, days_borrowed - Book.borrowing_period)

        return overdue_days * Book.late_fee_per_day

    def get_borrowed_copies(self):
        """Return the number of currently borrowed copies."""

        return self.total_copies - self.available_copies

    def add_copies(self, quantity=1):
        """Increase total and available inventory."""

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        self.total_copies += quantity
        self.available_copies += quantity


# ==========================================
# APPLICATION FUNCTIONS
# ==========================================

def restock_category(books, category, quantity=1):
    """Add copies to every book in the specified category."""

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    for book in books:
        if book.category.lower() == category.lower():
            book.add_copies(quantity)


def calculate_total_inventory(books):
    """Calculate the total number of physical copies."""

    return sum(book.total_copies for book in books)


def search_books(books, keyword):
    """Return matching book objects using case-insensitive search."""

    keyword = keyword.lower()

    return [
        book
        for book in books
        if keyword in book.title.lower()
    ]


def generate_library_report(books):
    """Generate a complete inventory report."""

    total_book_records = len(books)

    total_copies = calculate_total_inventory(books)

    available_copies = sum(
        book.available_copies for book in books
    )

    borrowed_copies = sum(
        book.get_borrowed_copies() for book in books
    )

    available_titles = sum(
        1 for book in books if book.is_available()
    )

    unavailable_titles = total_book_records - available_titles

    # Prevent division by zero
    if total_copies == 0:
        inventory_utilization = 0.0
    else:
        inventory_utilization = round(
            (borrowed_copies / total_copies) * 100, 2
        )

    return {
        "library_name": Book.library_name,
        "total_book_records": total_book_records,
        "total_copies": total_copies,
        "available_copies": available_copies,
        "borrowed_copies": borrowed_copies,
        "available_titles": available_titles,
        "unavailable_titles": unavailable_titles,
        "inventory_utilization": inventory_utilization
    }


# ==========================================
# CREATE BOOK OBJECTS
# ==========================================

books = [
    Book(101, "Python Programming", "Alex", "Programming", 5),
    Book(102, "Database Fundamentals", "Mary", "Database", 3),
    Book(103, "Web Development", "John", "Programming", 4),
    Book(104, "Computer Networks", "David", "Networking", 2),
    Book(105, "Linux Essentials", "Sarah", "Operating Systems", 6)
]

print(f"=== {Book.library_name.upper()} ===")
print(f"Total book records created: {Book.total_books}")


# ==========================================
# BORROWING OPERATIONS
# ==========================================

borrowing_requests = {
    101: 3,
    102: 3,
    103: 1,
    104: 2,
    105: 2
}

for book in books:
    if book.book_id in borrowing_requests:
        quantity = borrowing_requests[book.book_id]
        book.borrow_book(quantity)

print("\n=== INVENTORY AFTER BORROWING ===")

for book in books:
    print(book.display_info())


# ==========================================
# ADVANCED DATA PROCESSING
# ==========================================

print("\n=== DATA PROCESSING ===")

# Filter available books
available_books = list(
    filter(lambda book: book.is_available(), books)
)

# Extract available book titles
available_book_titles = [
    book.title for book in available_books
]

print(f"Available titles: {available_book_titles}")

# Map book IDs to available copies
available_books_lookup = {
    book.book_id: book.available_copies
    for book in books
}

print(f"Availability lookup: {available_books_lookup}")

# Extract unique categories
categories = {
    book.category for book in books
}

print(f"Categories: {categories}")

# Calculate total available copies
total_available_copies = sum(
    book.available_copies for book in books
)

print(f"Total available copies: {total_available_copies}")

# Calculate total borrowed copies
total_borrowed_copies = sum(
    book.get_borrowed_copies() for book in books
)

print(f"Total borrowed copies: {total_borrowed_copies}")

# Sort all books by available copies
sorted_book_titles = [
    book.title
    for book in sorted(
        books,
        key=lambda book: book.available_copies,
        reverse=True
    )
]

print(f"Sorted titles: {sorted_book_titles}")

# Calculate late fees using map and lambda
days = [7, 14, 20, 30]

late_fees = list(
    map(
        lambda day: books[0].calculate_late_fee(day),
        days
    )
)

print(f"Borrowing durations: {days}")
print(f"Late fees: {late_fees}")


# ==========================================
# RESTOCKING OPERATIONS
# ==========================================

print("\n=== RESTOCKING INVENTORY ===")

previous_inventory = calculate_total_inventory(books)

restock_category(books, "Programming", 3)

updated_inventory = calculate_total_inventory(books)

print(f"Previous inventory: {previous_inventory}")
print(f"Updated inventory: {updated_inventory}")
print(f"Copies added: {updated_inventory - previous_inventory}")

for book in books:
    print(
        f"{book.title}: "
        f"{book.available_copies}/{book.total_copies} available"
    )


# ==========================================
# SEARCHING OPERATIONS
# ==========================================

print("\n=== SEARCH RESULTS ===")

keyword = "python"
results = search_books(books, keyword)

if results:
    for book in results:
        print(book.display_info())
else:
    print("No matching books found")


# ==========================================
# TEST SHARED CLASS ATTRIBUTES
# ==========================================

print("\n=== SHARED CLASS ATTRIBUTES ===")

print(f"Original late fee: KES {Book.late_fee_per_day}")
print(f"Original borrowing period: {Book.borrowing_period} days")

# Preserve original settings
original_late_fee = Book.late_fee_per_day
original_borrowing_period = Book.borrowing_period

# Change the shared late fee rate
Book.late_fee_per_day = 30

print(f"\nUpdated late fee: KES {Book.late_fee_per_day}")

print(
    f"Late fee for 20 days: "
    f"KES {books[0].calculate_late_fee(20)}"
)

# Change the shared borrowing period
Book.borrowing_period = 21

print(f"\nUpdated borrowing period: {Book.borrowing_period} days")

print(
    f"Late fee for 20 days: "
    f"KES {books[0].calculate_late_fee(20)}"
)

# Restore original settings
Book.late_fee_per_day = original_late_fee
Book.borrowing_period = original_borrowing_period


# ==========================================
# EXCEPTION HANDLING TESTS
# ==========================================

print("\n=== VALIDATION TESTS ===")

# Save inventory state before invalid operations
inventory_before_tests = [
    (book.total_copies, book.available_copies)
    for book in books
]

book_count_before_tests = Book.total_books

# Test 1: Invalid book creation
try:
    invalid_book = Book(
        106, "Invalid Book", "Peter", "Programming", -2
    )
except ValueError as error:
    print(f"Test 1 - Book creation: {error}")

# Test 2: Excessive borrowing
try:
    books[0].borrow_book(100)
except ValueError as error:
    print(f"Test 2 - Borrowing: {error}")

# Test 3: Excessive returning
try:
    books[0].return_book(100)
except ValueError as error:
    print(f"Test 3 - Returning: {error}")

# Test 4: Zero borrowing quantity
try:
    books[0].borrow_book(0)
except ValueError as error:
    print(f"Test 4 - Zero quantity: {error}")

# Test 5: Negative borrowing quantity
try:
    books[0].borrow_book(-2)
except ValueError as error:
    print(f"Test 5 - Negative borrowing: {error}")

# Test 6: Negative restocking quantity
try:
    books[0].add_copies(-2)
except ValueError as error:
    print(f"Test 6 - Adding copies: {error}")

# Test 7: Negative borrowing duration
try:
    books[0].calculate_late_fee(-5)
except ValueError as error:
    print(f"Test 7 - Late fee: {error}")

# Test 8: Zero returning quantity
try:
    books[0].return_book(0)
except ValueError as error:
    print(f"Test 8 - Zero return: {error}")

# Test 9: Invalid category restocking
try:
    restock_category(books, "Programming", 0)
except ValueError as error:
    print(f"Test 9 - Restocking: {error}")

# Test 10: Zero additional copies
try:
    books[0].add_copies(0)
except ValueError as error:
    print(f"Test 10 - Zero additional copies: {error}")

# Test 11: Negative returning quantity
try:
    books[0].return_book(-1)
except ValueError as error:
    print(f"Test 11 - Negative return: {error}")


# ==========================================
# VERIFY DATA INTEGRITY
# ==========================================

inventory_after_tests = [
    (book.total_copies, book.available_copies)
    for book in books
]

print(
    "\nInventory unchanged:",
    inventory_before_tests == inventory_after_tests
)

print(
    "Book counter unchanged:",
    book_count_before_tests == Book.total_books
)


# ==========================================
# TEST SUCCESSFUL RETURN
# ==========================================

print("\n=== SUCCESSFUL RETURN TEST ===")

book = books[1]

print(f"Book: {book.title}")
print(f"Available before return: {book.available_copies}")

book.return_book(1)

print(f"Available after return: {book.available_copies}")
print(f"Borrowed copies: {book.get_borrowed_copies()}")

# Borrow the returned copy again to restore inventory
book.borrow_book(1)

print(f"Available after restoring: {book.available_copies}")


# ==========================================
# BONUS: GENERATE LIBRARY REPORT
# ==========================================

print("\n=== FINAL LIBRARY REPORT ===")

report = generate_library_report(books)

for key, value in report.items():
    formatted_key = key.replace("_", " ").title()

    if key == "inventory_utilization":
        print(f"{formatted_key}: {value:.2f}%")
    else:
        print(f"{formatted_key}: {value}")


# ==========================================
# TEST EMPTY INVENTORY
# ==========================================

print("\n=== EMPTY INVENTORY TEST ===")

empty_report = generate_library_report([])

print(empty_report)
