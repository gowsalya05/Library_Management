from database import con, cursor

def add_book():
    book_id = int(input("Enter Book ID: "))
    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")
    quantity = int(input("Enter Quantity: "))

    cursor.execute("""
        INSERT INTO BOOKS
        VALUES (:1, :2, :3, :4)
    """, (book_id, name, author, quantity))

    con.commit()
    print("Book Added Successfully!")


def view_books():
    cursor.execute("SELECT * FROM BOOKS")

    for book in cursor:
        print(book)


def search_book():
    name = input("Enter Book Name: ")

    cursor.execute("""
        SELECT * FROM BOOKS
        WHERE UPPER(BOOK_NAME) = UPPER(:name)
    """, {"name": name})

    result = cursor.fetchall()

    if result:
        for book in result:
            print(book)
    else:
        print("Book Not Found!")


def update_book():
    book_id = int(input("Enter Book ID: "))
    quantity = int(input("Enter New Quantity: "))

    cursor.execute("""
        UPDATE BOOKS
        SET QUANTITY = :1
        WHERE BOOK_ID = :2
    """, (quantity, book_id))

    con.commit()
    print("Book Updated Successfully!")


def delete_book():
    book_id = int(input("Enter Book ID: "))

    cursor.execute("""
        DELETE FROM BOOKS
        WHERE BOOK_ID = :1
    """, (book_id,))

    con.commit()
    print("Book Deleted Successfully!")


while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        update_book()

    elif choice == "5":
        delete_book()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
