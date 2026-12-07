# Buggy shopping list program

shopping_list = ["apples", "bananas", "milk"]

print("Your shopping list is:")
for item in shopping_list:
    print(item)

# Try to remove an item
remove_item = input("What item do you want to remove? ")
shopping_list.remove(remove_item)   # <-- BUG: wrong method name

# Add a new item
new_item = input("What item do you want to add? ")
shopping_list.append(new_item)          # <-- BUG: wrong syntax for append

# Print updated list
print("Updated shopping list:")
for i in range(len(shopping_list)): # <-- BUG: off-by-one error
    print(shopping_list[i])
