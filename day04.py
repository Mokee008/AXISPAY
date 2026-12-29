n = int(input("Number: "))
print("Positive" if n > 0 else "Zero or negative")
print("Even" if n % 2 == 0 else "Odd")
print("Grade:", "A" if n >= 80 else "B" if n >= 50 else "C")
for i in range(1, 6):
    print(n, "x", i, "=", n * i)
total = 0
i = 1
while i <= 10:
    total += i
    i += 1
print("Sum 1-10:", total)
