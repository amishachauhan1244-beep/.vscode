#define the menu of restro
menu = {
'Pizza':60,
'Pasta':50,
'Burger':50,
'Salad':30,
'Coffee':30,
'Coldrink':25,
'Pastries':35,
}
print(menu)

#Greet
print("Welcome to PY RESTAURENT")
print(" Pizza: Rs60\n Pasta: Rs50\n Burger: Rs50\n Salad : Rs30\n Coffee : Rs30\n Coldrink: Rs25\n Pastries: Rs35")

order_total=0
#50+60=110

item_1= input("Enter the name of item you want to order= ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"your item {item_1} has been added to your order")

else:
    print(f"Ordered item {item_1} is not available yet!")

another_order = input("Do you want to add another item? (Yes/No)")
if another_order == "Yes":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to order")
    else:
        print(f"Orderd item {item_2} is not available!")
print(f"The total amount of item to pay is {order_total}")                    
