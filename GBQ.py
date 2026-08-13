print("Grocery Store Billing")
customers_served = 0 
total_sales = 0
low_price = 0
medium_price = 0
high_price = 0
while True:
    customer_name = input("Enter customer name")
    if customer_name.lower() == "done":
        break
    item_count = int(input("Enter number of grocery items: "))
    if item_count <= 0:
        print("Error: Number of items must be greater than 0 ")
        continue
    customer_total = 0
    item_number = 1
    while item_number <= item_count:
        print("Item", item_number)
        item_name = input("Enter item name: ")
        price = float(input("Enter item price: "))
        quainty = int(input("Enter a quainty"))
        item_total = price * quainty
        customer_total += item_total
        if price < 5:
            low_price += 1
        elif price <= 10:
            medium_price += 1
        else:
            high_price += 1
        item_number += 1
    customers_served += 1
    total_sales += customer_total
    print("Customer:", customer_name)
    print("Customer total: ", format(customer_total, " 2f"))
categories = ["Low price", "Medium price", "High price "]
counts = [low_price, medium_price, high_price]
