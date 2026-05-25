# Write a Python program that takes a number as input from the user and checks whether the number is an Armstrong number or not using loops.
# An Armstrong number is a number where the sum of each digit raised to the power of the total number of digits is equal to the original number.

num = int(input("Enter a number: "))

order = len(str(num))

temp = num
sum = 0

while temp > 0:
    digit = temp % 10
    sum += digit ** order
    temp //= 10

if sum == num:
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")