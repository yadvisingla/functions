# make a function

def Strawberry_street():
    print("Welcome to the strawberry shop!")
    print("Enjoy")

Strawberry_street()

price_per_kg = float(input("Enter the price per kg of strawberries: "))
quantity_strawberry = int(input("Enter the quantity of strawberries in kg: "))

def total_costofstrawberries(price_per_kg, quantity_strawberry):
    total_cost = price_per_kg * quantity_strawberry
    return total_cost

total = total_costofstrawberries(price_per_kg, quantity_strawberry)
print(f"The total cost of strawberries is: ${total:.2f}")


amount_paid = float(input("Enter the amount paid: "))

def change(amount_paid, total):
    change_due = amount_paid - total
    return change_due

change_due = change(amount_paid, total)
print(f"The change due is ${change_due:.2f}")
