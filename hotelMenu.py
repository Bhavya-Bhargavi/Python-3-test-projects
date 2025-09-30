menu ={
    'pizza': 10,
    'pasta': 8,
    'salad': 6,
    'dessert': 5,
    'drink': 3,
    'coffee': 40,
    'tea': 20,
    'juice': 150,
    '9water': 10,
    'sandwich': 12,
    'soup': 7,
    'fries': 5,
    'cake': 15
    }

print("Menu loading completed.")
# print("pizza : 10\npasta : 30\nsalad : 20\ndessert : 15\ndrink : 10\ncoffee : 40\ntea : 20\njuice : 150\nwater : 10\nsandwich : 12\nsoup : 7\nfries : 5\ncake : 15")
for item, price in menu.items():
    print(f"{item} : {price}")

order_total = 0

while True:
    item_1 = input("Enter the name you want to order or type 'exit' to leave = ")
    if item_1 == "exit":
        break
    if item_1 in menu:
        order_total += menu[item_1]
        print(f"added {item_1} is added to your order")
    else:
        print(f"ordered item {item_1} is not available in the menu")

    item_2 = input("Do you wish to order anything other item (yes/no)? ")

    if item_2 == "yes" :
        item2 = input("enter the second item you want to order = ")
    if item2 in menu : 
        order_total += menu[item2]
        print(f"added {item2} is added to your order")
    else : 
        print(f"your specified item {item2} is not in the menu")

    print(f"the total amount is {order_total}")