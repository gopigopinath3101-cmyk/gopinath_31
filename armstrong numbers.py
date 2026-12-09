def is_armstrong(num):
    
    num_str = str(num)
    num_digits = len(num_str)
    
    total_sum = sum(int(digit) ** num_digits for digit in num_str)
    
    return total_sum == num

number = int(input("Enter a number: "))

if is_armstrong(number):
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is NOT an Armstrong number.")