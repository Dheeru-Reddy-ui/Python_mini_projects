def add_book(catalog, book_id, title, author, year):
    # The value is stored as a tuple (title, author, year)
    catalog[book_id] = (title, author, year)
    print(f"Added: '{title}' to the catalog (ID: {book_id}).")

def borrow_book(catalog, borrowed_books, book_id):
    # Check if the book exists in the catalog
    if book_id not in catalog:
        print(f"Error: Book ID {book_id} does not exist.")
    # Check if it is already in the borrowed list
    elif book_id in borrowed_books:
        print(f"Error: Book ID {book_id} is already borrowed.")
    else:
        borrowed_books.append(book_id)
        print(f"Borrowed: '{catalog[book_id][0]}' (ID: {book_id}).")

def return_book(borrowed_books, book_id):
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print(f"Returned: Book ID {book_id}.")
    else:
        print(f"Error: Book ID {book_id} was not borrowed.")

def register_member(members, member_id):
    # Sets automatically ignore duplicates, but we can check to print a custom message
    if member_id in members:
        # Silently ignoring duplicate as requested
        pass 
    else:
        members.add(member_id)
        print(f"Registered new member: {member_id}")

def show_available(catalog, borrowed_books):
    print("\n--- Available Books in Catalog ---")
    available = False
    for book_id, details in catalog.items():
        if book_id not in borrowed_books:
            title, author, year = details
            print(f"[{book_id}] '{title}' by {author} ({year})")
            available = True
            
    if not available:
        print("No books are currently available.")
    print("----------------------------------\n")


def main():
    # 1. Initialize the required data structures
    catalog = {}          # Dictionary for books
    borrowed_books = []   # List for issued books
    members = set()       # Set for unique members

    print("--- 1. Adding 4 Books ---")
    add_book(catalog, 101, "The Great Gatsby", "F. Scott Fitzgerald", 1925)
    add_book(catalog, 102, "1984", "George Orwell", 1949)
    add_book(catalog, 103, "To Kill a Mockingbird", "Harper Lee", 1960)
    add_book(catalog, 104, "The Catcher in the Rye", "J.D. Salinger", 1951)

    print("\n--- 2. Registering 3 Members (With one duplicate) ---")
    register_member(members, "M001")
    register_member(members, "M002")
    register_member(members, "M003")
    register_member(members, "M002") # Trying to add a duplicate (Will be silently ignored)
    print(f"Active Member IDs: {members}")

    print("\n--- 3. Borrowing 2 Books ---")
    borrow_book(catalog, borrowed_books, 101)
    borrow_book(catalog, borrowed_books, 103)
    
    # Optional: Proving that trying to borrow an already borrowed book fails
    borrow_book(catalog, borrowed_books, 101)

    print("\n--- 4. Returning 1 Book ---")
    return_book(borrowed_books, 101)

    print("\n--- 5. Showing Available Books ---")
    show_available(catalog, borrowed_books)

if __name__ == "__main__":
    main()