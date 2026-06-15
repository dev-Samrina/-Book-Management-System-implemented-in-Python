from inventory import books

def create():

    book_name = input("Enter Book Name: ")
    book_qty = int(input("Enter Initial Book Quantity: "))

    new_book={
            "name": book_name,
            "qty": book_qty
        }
    books.append(new_book)

    print(f"Book Name : {book_name} Added Successfully!")