# MAIN FUNCTION
def main():
    items_sorted = sorted(items, key=lambda x: x['stock'], reverse=True)
    itemSelection(items_sorted)

items = [
    {'item_id': 1001, 'item_name': 'Teh Tarik', 'price': 3.50, 'stock': 10},
    {'item_id': 1002, 'item_name': 'Mineral Water', 'price': 1.50, 'stock': 15},
    {'item_id': 1003, 'item_name': 'Pepsi', 'price': 2.80, 'stock': 18},
    {'item_id': 1004, 'item_name': 'Coffee', 'price': 4.00, 'stock': 0},
    {'item_id': 1005, 'item_name': 'Ice Lemon Tea', 'price': 2.50, 'stock': 2},
]


# VENDING MACHINE LAYOUT
def vm_layout(items):
    print()
    print("|                  VENDING MACHINE             |")
    print()
    print("| Item ID |    Item Name    | Price    | Stock |")
    print("|---------|-----------------|--------  |-------|")

    
# LOOP THROUGH ITEMS, PRINT AND REPEAT.
    for item in items:
        print("| {:<7} | {:<15} | RM {:<5} | {:<5} |".format(
        item['item_id'], item['item_name'], item['price'], item['stock'])) #align items to the left
    print()
    print ("0. Quit") # user enters 0 to quit the function
    print()


# RECEIVE ITEMS
def get_item_by_id(items, item_id):
    for item in items:

        if item ['item_id'] == item_id:
            return item
    return None 


# ITEM SELECTION
def itemSelection(items_sorted):
    while True:
        vm_layout(items_sorted)
        try:
            
            item_id = int(input("Enter Your Selection >> "))
            
            if item_id == 0:
                print("Thank you.")
                break
            
            selected_item = get_item_by_id(items_sorted, item_id)
            
            if selected_item is None:
                print("Invalid Item ID. Please try again.") # invalid item id
                continue
            
            if selected_item['stock'] <= 0:
                print("There is no stock left for this item.") # for when there are no stocks
                print("Please select another item.")
                continue
            
            payment(selected_item)
            
        except ValueError:
            print("Invalid choice. Input a choice listed in the machine.")


# PAYMENT PROCESS
def payment(selected_item):
    total_inserted = 0.0 # to make the initial 0
    print()
    print(f"You have selected {selected_item['item_name']}.")
    while total_inserted < selected_item['price']:
        change = selected_item['price'] - total_inserted
        print(f"Please Pay RM{change:.2f}") # to ensure there are 2 decimal places
        print()
        print("Enter -1 to cancel purchase")

        try:
            inserted = float(input(f"Enter amount paid by customer >> RM"))
            if inserted == -1: # when users want to exit
                print("Transaction cancelled.")
                break
            if inserted < 0:
                print("Invalid amount. Please enter amount.")
                continue

            total_inserted += inserted
            change = total_inserted - selected_item['price']

            if total_inserted >= selected_item['price']:

                selected_item['stock'] -= 1 # reduce stock by 1 after purchase
                if change > 0:
                    print()
                    print(f"Your change is >> RM{change:.2f}")
                    print("Thank you for your purchase")
                    print()
                else:
                    print("Thank you for your purchase.")
                    print()
                break

        except ValueError:
            print("Invalid input. Please enter a valid amount.")
    
main()