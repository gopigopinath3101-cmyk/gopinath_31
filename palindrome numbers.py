def palindrome(num, temp=0):
    if num == 0:
        return temp
    return palindrome(num // 10, temp * 10 + num % 10)

number = int(input("Enter a number: "))
reverse = palindrome(number)

if number == reverse:
    print(number, "is a Palindrome")
else:
    print(number, "is not a Palindrome")