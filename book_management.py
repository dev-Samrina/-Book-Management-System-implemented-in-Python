from menu import main_menu, close_menu
from massage import close
from heading import heading
from create import create
from search import book_search
from update import update
from delete import delete
from inventory import books

while True:

    main_menu()

    choice = input("Enter your choice: ")

    if choice == "0":
        close()
        break

    elif choice == "1":

        heading("Create a Book")
        create()

        close_menu()

        if input("Enter your choice: ") == "0":
            close()
            break

    elif choice == "2":

        heading("List of Books")

        print(f"{'-'*50}")
        print(f"|{'SL No':^5}|{'Book Name':^20}|{'Quantity':^20}|")
        print(f"{'-'*50}")

        for index, book in enumerate(books, 1):
            print(f"|{index:^5}|{book['name']:^20}|{book['qty']:^20}|")
            print(f"{'-'*50}")

        close_menu()

        if input("Enter your choice: ") == "0":
            close()
            break

    elif choice == "3":

        heading("Sell Books")

        book_search()

        close_menu()

        if input("Enter your choice: ") == "0":
            close()
            break

    elif choice == "4":

        heading("Update Books")

        
        update()

        close_menu()

        if input("Enter your choice: ") == "0":
            close()
            break

    elif choice == "5":

        heading("Delete Books")

        delete()

        close_menu()

        if input("Enter your choice: ") == "0":
            close()
            break