'''You are managing a restaurant's menu. Write a program to update the menu by
 adding or removing items and allow users to check if a particular item is available.

Requirements:

- Use functions for adding, removing, and checking menu items.

- Handle cases where the item to be removed does not exist.

Input Example:

initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]

add_item = "Tacos"

remove_item = "Salad"

check_item = "Pizza"

Expected Output:

Updated menu: ["Pizza", "Burger", "Pasta", "Tacos"]

Availability: "Pizza is available"

'''

def add_item(menu,item):
    if item not in menu:
        menu.append(item)
    else:
        print(item,"is already available in the menu")

def remove_item(menu,item):
    if item in menu:
        menu.remove(item)
    else:
        print(item,'is not available in the menu')

def check_item(menu,item):
    if item in menu:
        print("Availability: ",item," is available")
    else:
        print(item,"is not available")

menu=[]
x=input("Do you want to add anything to menu (Yes/No) : ")
while x.lower()=="yes":
    item1=input("Please enter an item: ")
    add_item(menu,item1)
    print("Updated menu",menu)
    x=input("Do you want to add anything to menu (Yes/No) : ")


y=input("Do you want to remove an item from menu (Yes/No) : ")
if(y.lower()=="yes"):
    item2=input("Please enter an item to remove: ")
    remove_item(menu,item2)
    print("Updated menu",menu)


print("Check for Availability")
item=input("Please enter an item to check for availability: ")
check_item(menu,item)



