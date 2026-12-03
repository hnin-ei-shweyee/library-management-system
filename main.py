import database as db

db.create_tables()

while True:
    print("\n--- Library Menu ---")
    print("1. Add a Member")
    print("2. View All Members")
    print("3. Add a Book")
    print("4. View All Books")
    print("5. Borrow a Book")
    print("6. Return a Book")
    print("7. Delete a Book")
    print("8. Delete a Member")
    print("9. Exit")

    choice = input("Choose an option (1-9): ").strip()

    if choice == "1":
        name = input("Enter member name: ")
        email = input("Enter member email: ")
        if db.add_member(name, email):
            print("Success: Member added!")

    elif choice == "2":
        members = db.get_all_members()
        if not members:
            print("No members found.")
        for m in members:
            print(f"ID: {m[0]} | Name: {m[1]} | Email: {m[2]}")

    elif choice == "3":
        title = input("Enter book title: ")
        author = input("Enter book author: ")
        if db.add_book(title, author):
            print("Success: Book added!")

    elif choice == "4":
        books = db.get_all_books()
        if not books:
            print("No books found.")
        for b in books:
            status = f"Borrowed by Member ID {b[3]}" if b[3] else "Available"
            print(f"ID: {b[0]} | Title: {b[1]} | Author: {b[2]} | Status: {status}")

    elif choice == "5":
        try:
            book_id = int(input("Enter Book ID to borrow: "))
            member_id = int(input("Enter Member ID: "))
            if db.borrow_book(book_id, member_id):
                print("Success: Book borrowed!")
        except ValueError:
            print("Error: IDs must be numbers.")

    elif choice == "6":
        try:
            book_id = int(input("Enter Book ID to return: "))
            if db.return_book(book_id):
                print("Success: Book returned!")
        except ValueError:
            print("Error: Book ID must be a number.")

    elif choice == "7":
        try:
            book_id = int(input("Enter Book ID to delete: "))
            if db.delete_book(book_id):
                print("Success: Book deleted!")

        except ValueError:
            print("Error: Book ID must be a number.")
    
    elif choice == "8":
        try:
            member_id = int(input("Enter member ID to delete: "))
            if db.delete_member(member_id):
                print("Success: Member deleted!")
            else:
                print("Member could not be deleted (check ID or borrowed books).")
        except ValueError:
            print("Error: Member ID must be a number.")

    elif choice == "9":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please pick 1 to 9.")