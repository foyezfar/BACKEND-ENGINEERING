num = int(input("Enter a number: "))

reversed_num = 0
digits = []

temp = num
while temp > 0:
    digit = temp % 10
    digits.insert(0, digit)    # keep order correct
    reversed_num = reversed_num * 10 + digit
    temp = int(temp / 10)   #temp = temp // 10   # floor division operator

print("Original number:", num)
print("Reversed number:", reversed_num)
print("Digits extracted:", digits)


# Step 1: Extract last digit
# digit = 1234 % 10 = 4
# reversed_num = 0 * 10 + 4 = 4
# num = 1234 // 10 = 123

# Step 2: Next digit
# digit = 123 % 10 = 3
# reversed_num = 4 * 10 + 3 = 43
# num = 123 // 10 = 12

# Step 3: Next digit
# digit = 12 % 10 = 2
# reversed_num = 43 * 10 + 2 = 432
# num = 12 // 10 = 1

# Step 4: Last digit
# digit = 1 % 10 = 1
# reversed_num = 432 * 10 + 1 = 4321
# num = 1 // 10 = 0  # loop ends


# append(digit)

# 👉 Always adds the digit to the end of the list.

# Example:

# digits = []
# digits.append(6)   # [6]
# digits.append(7)   # [6, 7]
# digits.append(8)   # [6, 7, 8]


# insert(0, digit)

# 👉 Inserts the digit at index 0 (the beginning of the list).

# Example:

# digits = []
# digits.insert(0, 6)   # [6]
# digits.insert(0, 7)   # [7, 6]
# digits.insert(0, 8)   # [8, 7, 6]

# ✅ Summary:

# Use append() → digits stored in reverse order

# Use insert(0, digit) → digits stored in original order