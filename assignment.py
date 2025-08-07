# 1. Create an empty list called my_list
my_list = []

# 2. Append elements: 10, 20, 30, 40
my_list.extend([10, 20, 30, 40])

# 3. Insert 18 at the second position (index 1)
my_list.insert(1, 18)

# 4. Extend with [60, 60, 70]
my_list.extend([60, 60, 70])

# 5. Remove the last element
my_list.pop()

# 6. Sort in ascending order
my_list.sort()

# 7. Find and print the index of 30
print("Index of 30:", my_list.index(30))