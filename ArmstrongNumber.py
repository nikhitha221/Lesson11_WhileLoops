number = int(input("Enter a number"))
temporary = number
sum = 0
while temporary > 0:
    digit = temporary % 10
    temporary = temporary // 10
    sum = sum + (digit ** 3)
if sum == number:
    print("It is an armstrong number")
else:
    print("It is not an armstrong number")