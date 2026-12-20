#DEFINE THE MENU OF RESTUARENT
menu={
    'Pizza':40,
    'Pasta':90,
    'Coffe':100,
    'Salad':120,
    'Burger':50

}
#greet
print("Welcome to my ANU'S restaurant")
print("Pizza:40\n,Pasta:90\nCoffe:100,\nSalad:120,\n Burger:50")


order_total=0

item_1=input("Enter the name your item you want to order=").title()
if item_1 in menu:
    order_total+=menu[item_1]
    print(f"Your item{item_1} has been added to your order.")
else:
    print("Ordered item {item_1} is not available yet")

another_order = input("Do you want to add another item?(yes/no)").lower()
if another_order=="yes":
    item_2=input("Enter the name of second item=").title()
    if item_2 in menu:
        order_total +=menu[item_2]
        print("Your order {item_2} is added to order")
    else:
        print(f"order item {item_2} is not available!")
print(f"The total amount of items to pay is {order_total}")        




