from inventory import books

def update():

    search = input("Enter Book Name: ")

    for book in books:

        if search.lower() == book["name"].lower():

            update_qty = int(input("Enter Update Quantity: "))

            if update_qty > 0:
                book["qty"] += update_qty
                print("Book Updated Successfully!")
            else:
                print("Invalid Quantity!")

            return

    print("Book Not Found!")