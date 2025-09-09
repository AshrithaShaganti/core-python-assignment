#1. E-Commerce Cart System** 


def cal_total(items):
    if not items:
        return "The cart is empty! Please add some items"
    total=sum(items.values())
    if len(items)>5:
        discount=total*0.10
        total-=discount
        return "Total Price: "+str(round(total,2)) +" (10% discount applied)"
    else:
        return "Total Price:"+str(round(total,2))
    

cart1 = {'Laptop': 50000, 'Headphones': 2000, 'Mouse': 500, 'Keyboard': 1500,'camera':30000,'Mobile':123000}
cart2={}
cart3= {'Laptop': 50000, 'Headphones': 2000, 'Mouse': 500, 'Keyboard': 1500}

print(cal_total(cart1))
print(cal_total(cart2))
print(cal_total(cart3))