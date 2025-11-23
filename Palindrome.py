number = int(input("Enter a number"))
temporary = number
rev = 0
while temporary > 0:
    remainder = temporary % 10
    rev = (rev * 10) + remainder
    temporary = temporary // 10
if rev == number:
    print("It is a palindrome number")
else:
    print("It is not a palindrome number")