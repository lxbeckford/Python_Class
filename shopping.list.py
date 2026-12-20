list =[]

print("enter your grocery list here")

for number in range(1,4):
    grocery = input(f"grocery {number}:").strip()
    list.append(grocery)

print("\n your grocery list:")

for grocery in list:
    print("-", grocery.title())

print("total amount:", len(list))