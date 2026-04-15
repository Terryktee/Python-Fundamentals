# Single variable to store multiple values
#Methods are used same as in strings

fruits = ["apple","orange","banana","coconut"]
print(len(fruits))

for fruit in fruits:
    print(fruit , end=" ")


#Sets

fruits_set = {"apple","orange","banana","coconut"}
fruits_tuple = ("apple","orange","banana","coconut")


foods=[]
prices=[]
total=0

while True:
    food = input("Enter food to buy(q to quit): ")

    if food.lower() == "q":
        break
    else:
        price = float(input(f"Enter the price of a {food}: $"))
        foods.append(food)
        prices.append(price)
print("----Your Cart----")
for food in foods:
    print(f"{food}" , end=" ")
for price in prices:
    print()
    print(f"${price:.2f}" , end=" ")
    total +=price

print()
print(f"Your total is ${total}")

