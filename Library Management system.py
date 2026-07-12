# Library Management System using Python

books = [
    {"id": "101", "name": "Engineering Chemistry", "author": "Unknown", "status": "Available"},
    {"id": "102", "name": "Engineering Physics", "author": "Unknown", "status": "Available"},
    {"id": "103", "name": "Engineering Mathematics", "author": "Unknown", "status": "Available"},
    {"id": "104", "name": "Python Programming", "author": "Unknown", "status": "Available"}
]


def view_books():
    print("\n--- Available Books ---")
    for book in books:
        print("Book ID:", book["id"])
        print("Book Name:", book["name"])
        print("Author:", book["author"])
        print("Status:", book["status"])
        print("-----------------------")


def add_book():
    book_id = input("Enter Book ID: ")
    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    books.append({
        "id": book_id,
        "name": name,
        "author": author,
        "status": "Available"
    })

    print("Book Added Successfully!")


def issue_book():
    book_id = input("Enter Book ID to issue: ")

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Available":
                book["status"] = "Issued"
                print("Book Issued Successfully!")
            else:
                print("Book is already issued!")
            return

    print("Book not found!")


def return_book():
    book_id = input("Enter Book ID to return: ")

    for book in books:
        if book["id"] == book_id:
            book["status"] = "Available"
            print("Book Returned Successfully!")
            return

    print("Book not found!")


while True:
    print("\n===== Library Management System =====")
    print("1. View Books")
    print("2. Add Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        view_books()

    elif choice == "2":
        add_book()

    elif choice == "3":
        issue_book()

    elif choice == "4":
        return_book()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")