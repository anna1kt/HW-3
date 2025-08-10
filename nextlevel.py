# Task 1
max_height = int(input("Введите максимальную высоту: "))

for i in range(1, max_height + 1):
    print("*" * i)
for i in range(max_height - 1, 0, -1):
    print("*" * i)

print()

#Task 2
for n in range(2, 101):
    prime = True
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            prime = False
            break
    if prime:
        print(n, end=" ")

print()
print()

#Task 3
width = int(input("Введите ширину (нечетное число): "))
print()

if width % 2 == 1:
    for i in range(0, width // 2 + 1):
        print(" " * i + "*" * (width - 2 * i))
    for i in range(width // 2 - 1, -1, -1):
        print(" " * i + "*" * (width - 2 * i))
else:
    print("Нужно ввести НЕчётное число!")