from inventory import books
from sell import sell

def book_search():
    found = False

    search = input("Enter Book Name: ")

    for book in books:

        inventory_book_name = book["name"]
        inventory_book_qty = book["qty"]

        if search.lower() == inventory_book_name.lower():

            found = True

            sell_qty = sell(inventory_book_qty)

            book["qty"] = sell_qty

            print(
                f"Book Name: {inventory_book_name} Sold Successfully!"
            )

            break

    if not found:
        print(f"Book Name: {search} Not Found!")