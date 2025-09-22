

p1 = int(input("how many slices of pizza does dad want? "))
p2 = int(input("how many slices of pizza does mom want? "))
p3 = int(input("how many slices of pizza does the son want? "))
p4 = int(input("how many slices of pizza does the daughter want? "))

slices_per_pizza = 8
totalslices = p1 + p2 + p3 + p4


wholepizza = (totalslices + slices_per_pizza - 1) // slices_per_pizza


leftover = (slices_per_pizza - (totalslices % slices_per_pizza)) % slices_per_pizza

print("Slices needed:", totalslices)
print("Pizzas to buy:", wholepizza)
print("Leftovers:", leftover)
