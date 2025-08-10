# Task 1
for i in range(1, 101):
    if i % 7 == 0:
        print(i, end=" ")

print()
print()

# Task 2
n = int(input("Введите число от 4 до 16: "))

if 4 < n < 16:
    factorial = 1
    for i in range(1, n + 1):
        factorial = factorial * i
    print(n,"! =", factorial)
else:
    print("Введите число от 4 до 16!")

print()
# Task 3
print("---Таблиця множення на 5---")
for i in range(1, 11):
    print(i, "x", 5, "=", i * 5)

print()
# Task 4 
height = int(input("Введите высоту: "))
width = int(input("Введите ширину: "))

for i in range(height):
    if i == 0 or i == height - 1:
        print("*" * width)
    else:
        print("*" + " " * (width - 2) + "*")
    
print()
