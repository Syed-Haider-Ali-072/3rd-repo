menu ={
    'pizza': 40,
    'pasta': 50,
    'burger': 60,
    'salad': 70,
    'coffee': 80,
}
print("***** Welcome to SYEDS Restaurant *****")
print(" Pizza: RS 40\n Pasta: RS 50\n Burger: RS 60\n Salad: RS 70\n Coffee: RS 80 ")
order_total = 0
item_1 = input("Enter the name of item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} has been added to your order ")

else:
    print(f"ordred item {item_1} is not Available yet !! ")
    
another_order = input("Do you want to add another item ? (YES / NO) ")
if another_order == "YES":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has been added to order ")
    else:
        print(f"ordered item {item_2} is not available yet !! ")
print(f"The total amount of items is to pay {order_total}")