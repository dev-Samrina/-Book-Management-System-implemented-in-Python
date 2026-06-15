from inventory import books

def delete():

    search = input("Enter Book Name: ")

    for book in books:

        if search.lower() == book["name"].lower():

            books.remove(book)
            print("Book Deleted Successfully!")
            return

    print("Book Not Found!")