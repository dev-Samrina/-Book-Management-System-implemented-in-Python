def sell(inventory_qty):

    sell_qty = int(input("Enter Sell Quantity: "))

    if sell_qty <= inventory_qty:
        print("Book sold successfully!")
        return inventory_qty - sell_qty

    print("Insufficient stock!")
    return inventory_qty