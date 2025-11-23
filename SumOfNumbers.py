sum = 0
number = int(input("Enter the number"))
i = 1
while i <= number:
    sum = sum + i
    i += 1
print(f"The sum of the natural numbers until {number} is {sum}")