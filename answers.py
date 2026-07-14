# ──────────────────────────────────────────────────────────────────────────────
# Program 1 – Numbers divisible by 3 (1 to 50)
# ──────────────────────────────────────────────────────────────────────────────
divisible_by_3 = [num for num in range(1, 51) if num % 3 == 0]

print("Numbers divisible by 3:", divisible_by_3)
print("Length of the list:", len(divisible_by_3))


# ──────────────────────────────────────────────────────────────────────────────
# Program 2 – Filter words longer than 5 characters
# ──────────────────────────────────────────────────────────────────────────────
words = ['python', 'fun', 'java', 'ai', 'data analysis', 'practice', 'patience', 'go']

filtered_words = list(filter(lambda word: len(word) > 5, words))
print("Words longer than 5 characters:", filtered_words)


# ──────────────────────────────────────────────────────────────────────────────
# Program 3 – Tax calculator using *args and map
# ──────────────────────────────────────────────────────────────────────────────
def calculate_tax(*salaries):
    try:
        taxes = list(map(lambda salary: salary * 0.10, salaries))
        return sum(taxes)

    except TypeError:
        print("Error: All salary values must be numeric.")

    except Exception as e:
        print("Unexpected error:", e)


total_tax = calculate_tax(2000, 3000, 5000)
print("Total Tax:", total_tax)

# Demonstrate error handling with a non-numeric value
result = calculate_tax(2000, 3000, "four", 5000)
if result is not None:
    print("Total Tax:", result)


# ──────────────────────────────────────────────────────────────────────────────
# Program 4 – Celsius to Fahrenheit conversion
# ──────────────────────────────────────────────────────────────────────────────
celsius_temps = [10, 20, 30, 40]

fahrenheit_temps = list(map(lambda c: (c * 9 / 5) + 32, celsius_temps))
above_100 = list(filter(lambda f: f > 100, fahrenheit_temps))

print("Fahrenheit temperatures:", fahrenheit_temps)
print("Temperatures above 100°F:", above_100)


# ──────────────────────────────────────────────────────────────────────────────
# Program 5 – Fibonacci generator
# ──────────────────────────────────────────────────────────────────────────────
def fibonacci(n):
    a = 0
    b = 1
    for _ in range(n):
        yield a
        a, b = b, a + b


fib_gen = fibonacci(10)

print("First 4 values using next():")
print(next(fib_gen))
print(next(fib_gen))
print(next(fib_gen))
print(next(fib_gen))

print("\nRemaining values using for loop:")
for num in fib_gen:
    print(num)


# ──────────────────────────────────────────────────────────────────────────────
# Program 6 – Student report with file I/O and JSON
# ──────────────────────────────────────────────────────────────────────────────
import json
import student_utils

students = []

with open("report.txt", "w") as report:
    for i in range(3):
        try:
            name = input(f"Enter name for student {i + 1}: ")

            marks = []
            for j in range(3):
                mark = float(input(f"  Enter mark {j + 1}: "))

                if mark < 0 or mark > 100:
                    raise ValueError("Marks must be between 0 and 100.")

                marks.append(mark)

            average = student_utils.calculate_average(*marks)
            grade = student_utils.get_grade(average)

            report.write(
                f"Name: {name} | Average: {average:.2f} | Grade: {grade}\n"
            )

            students.append({
                "name": name,
                "marks": marks,
                "average": average,
                "grade": grade
            })

        except ValueError as e:
            print(f"Invalid input: {e}. Skipping this student.")

# Save to JSON
with open("students.json", "w") as f:
    json.dump(students, f, indent=4)

# Display report.txt
print("\n--- Report File ---")
with open("report.txt", "r") as f:
    print(f.read())

# Display students.json
print("\n--- JSON File ---")
with open("students.json", "r") as f:
    print(f.read())

# Display report.txt line by line
print("\n--- Report File (Line by Line) ---")
with open("report.txt", "r") as f:
    lines = f.readlines()

for i, line in enumerate(lines, start=1):
    print(f"Line {i}: {line.strip()}")


# ──────────────────────────────────────────────────────────────────────────────
# Program 7 – Product inventory with generators and list comprehensions
# ──────────────────────────────────────────────────────────────────────────────
products = [
    {"name": "Shirt",   "category": "Fashion",     "quantity": 3,  "price": 1200},
    {"name": "Laptop",  "category": "Electronics", "quantity": 10, "price": 55000},
    {"name": "Jeans",   "category": "Fashion",     "quantity": 2,  "price": 800},
    {"name": "Phone",   "category": "Electronics", "quantity": 4,  "price": 20000},
    {"name": "Jacket",  "category": "Fashion",     "quantity": 6,  "price": 1500},
]


# Generator 1 – yields products with quantity below a threshold
def low_stock(products, threshold=5):
    for product in products:
        if product["quantity"] < threshold:
            yield product


# Generator 2 – yields products priced above a minimum
def expensive_items(products, min_price=1000):
    for product in products:
        if product["price"] > min_price:
            yield product


print("Low Stock Products:")
for product in low_stock(products):
    print(product)

print("\nExpensive Products:")
for product in expensive_items(products):
    print(product)

fashion_products = [
    product["name"].upper()
    for product in products
    if product["category"] == "Fashion"
]
print("\nFashion Products (uppercase):")
print(fashion_products)


# ──────────────────────────────────────────────────────────────────────────────
# Program 8 – Extended inventory with JSON export
# ──────────────────────────────────────────────────────────────────────────────
inventory = [
    {"name": "Laptop",      "price": 75000, "category": "Electronics", "quantity": 10},
    {"name": "Headphones",  "price": 2500,  "category": "Electronics", "quantity": 3},
    {"name": "T-Shirt",     "price": 499,   "category": "Fashion",     "quantity": 20},
    {"name": "Jeans",       "price": 1800,  "category": "Fashion",     "quantity": 4},
    {"name": "Blender",     "price": 3200,  "category": "Appliances",  "quantity": 0},
    {"name": "Sneakers",    "price": 1200,  "category": "Fashion",     "quantity": 7},
    {"name": "Microwave",   "price": 8500,  "category": "Appliances",  "quantity": 2},
]


# Generator – low stock items in inventory
def low_stock_inventory(inventory, threshold=5):
    for item in inventory:
        if item["quantity"] < threshold:
            yield item


# Generator – expensive items in inventory
def expensive_inventory(inventory, min_price=1000):
    for item in inventory:
        if item["price"] > min_price:
            yield item


print("\nLow Stock Inventory Items:")
for item in low_stock_inventory(inventory):
    print(item)

print("\nExpensive Inventory Items:")
for item in expensive_inventory(inventory):
    print(item)

# Save inventory to JSON
with open("inventory.json", "w") as f:
    json.dump(inventory, f, indent=4)

print("\nInventory saved to inventory.json successfully.")
