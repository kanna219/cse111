grades = {
    "John": 75,
    "Emily": 88,
    "Michael": 91,
    "Sophia": 64
}

# 【ここにコードを書いてください】
for name, score in grades.items():
    grades[name] = score + 5

print(grades)
# 期待する出力: {'John': 80, 'Emily': 93, 'Michael': 96, 'Sophia': 69}

employees = {
    "E01": ["Alice", "HR", 50000],
    "E02": ["Bob", "IT", 75000],
    "E03": ["Charlie", "Marketing", 60000],
    "E04": ["David", "IT", 85000]
}

total = 0
# 【ここにコードを書いてください】
for staff in employees.values():
    total += staff[2]
print(total/len(employees))

# 期待する出力: "Average salary: 67500.0"

shopping_cart = {
    "Milk": [2, 3.0],
    "Bread": [1, 2.5],
    "Eggs": [1, 4.0]
}

# 【ここにコードを書いてください】
for item_list in shopping_cart.values():
    shopping_cart[name] = item_list[1] * 1.1
    round(shopping_cart[name], 2)

print(shopping_cart)
# 期待する出力: {'Milk': [2, 3.3], 'Bread': [1, 2.75], 'Eggs': [1, 4.4]}

fruits_list = ["apple", "banana", "apple", "grape", "banana", "apple"]
fruit_counts = {}

# 【ここにコードを書いてください】

for fruit in fruits_list:
    if fruit not in fruit_counts:
        fruit_counts[fruit] = []
    else:
        fruit_counts[fruit] += 1
print(fruit_counts)
# 期待する出力: {'apple': 3, 'banana': 2, 'grape': 1}

devices = [
    ("iPhone", "Phone"),
    ("MacBook", "Laptop"),
    ("GalaxyS24", "Phone"),
    ("ThinkPad", "Laptop"),
    ("iPad", "Tablet")
]
categorized_devices = {}

# 【ここにコードを書いてください】
for category in devices:
    if category[1] not in categorized_devices:
        categorized_devices[category[1]] = []
    else:
        categorized_devices[category[1]] = category[0]

print(categorized_devices)

# 期待する出力: {'Phone': ['iPhone', 'GalaxyS24'], 'Laptop': ['MacBook', 'ThinkPad'], 'Tablet': ['iPad']}