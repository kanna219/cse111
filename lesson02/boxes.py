import math

all_items = int(input("Enter the number of items: "))
per_box = int(input("Enter the number of items per box: "))
print()
print(f"For {all_items} items, packing {per_box} items in each box, you will need {math.ceil(all_items / per_box)} boxes.")