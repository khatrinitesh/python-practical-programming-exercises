# Python basics

# Strings
name = "Nitesh"
print("String:", name)
print("Uppercase:", name.upper())

# Numbers
integer_number = 10
decimal_number = 3.5
print("Integers and floats:", integer_number, decimal_number)

# Boolean
is_learning = True  
print("Boolean:", is_learning)

# Lists (arrays)
fruits = ["apple", "banana", "cherry"]
print("List:", fruits)
fruits.append("orange")
print("List after append:", fruits)

# Tuple
coordinates = (10, 20)
print("Tuple:", coordinates)

# Dictionary (object)
student = {
    "name": "Nitesh",
    "age": 25,
    "is_student": True,
}
print("Dictionary:", student)

# Arithmetic operators
a = 12
b = 5
print("Arithmetic:")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

# Assignment operators
number = 10
number += 5
number -= 3
number *= 2
number /= 4
print("Assignment result:", number)

# Comparison operators
print("Comparison:")
print("Equal:", a == b)
print("Not equal:", a != b)
print("Greater than:", a > b)
print("Less than:", a < b)
print("Greater than or equal:", a >= b)
print("Less than or equal:", a <= b)

# Logical operators
print("Logical:")
print("and:", a > 10 and b < 10)
print("or:", a > 20 or b < 10)
print("not:", not (a > b))

# Conditional expression
result = "Adult" if integer_number >= 18 else "Minor"
print("Conditional expression:", result)

# Save to a file
file_name = "py-11122026-output.txt"
with open(file_name, "w", encoding="utf-8") as file:
    file.write("Hello, this is Python file handling.\n")
    file.write(f"Student name: {student['name']}\n")
    file.write(f"Coordinates: {coordinates}\n")

# Open a file
with open(file_name, "r", encoding="utf-8") as file:
    file_content = file.read()

print("Saved file content:")
print(file_content)