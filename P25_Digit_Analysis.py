"""P25: Count, sum, and reverse the digits using a loop."""
n = int(input("Enter a non-negative integer: "))
if n < 0: raise ValueError("Enter a non-negative integer.")
temp, count, total, reverse = n, 0, 0, 0
if temp == 0: count = 1
while temp > 0:
    digit = temp % 10
    count += 1
    total += digit
    reverse = reverse * 10 + digit
    temp //= 10
print(f"Digit count: {count}\nDigit sum: {total}\nReversed number: {reverse}")
