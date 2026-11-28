name = input("enter customer name: ")

items = ["shoes", "clothes", "smartphone", "smartwatch", "bluetooth speaker"]

purchase_amount = []

for i in range(5):
    amount = float(input("enter purchase amount of " + items[i] + ": "))
    purchase_amount.append(amount)

total_purchase = 0

for i in range(5):
    total_purchase = total_purchase + purchase_amount[i]


print("Customer name: ",name)
print("Price of shoes: Rs.  ",purchase_amount[0])
print("Price of clothes: Rs.  ",purchase_amount[1])
print("Price of smartphone: Rs.  ",purchase_amount[2])
print("Price of smartwatch: Rs.  ",purchase_amount[3])
print("Price of bluetooth speaker: Rs.  ",purchase_amount[4])
print("The total purchase amount is: Rs.  ",total_purchase)
print("modified code in local environment")
print("modified code in github repository")
