numbers = [1, 2, 4, 6, 8]

n = 8

missing = []

for num in range(1, n + 1):
    if num not in numbers:
        missing.append(num)

print("Missing numbers:", missing)