# 1. Function to add two numbers.
def add(a,b):
    a=int(input("enter a values:"))
    b=int(input("enter b values:"))
    c=a+b
    return c
print("addition:",add("a","b"))

# 2. Function to find the largest of two numbers.
# def large(a,b):
#     a=int(input("enter a values:"))
#     b=int(input("enter b values:"))
#     if a>b:
#         return a
#     return b
# print("large number is:",large("a","b"))
   
# 3. Function to check whether a number is even or odd.
# def even_or_odd(a):
#     a=int(input("enter a values:"))
#     if a%2==0:
#         return "even"
#     return "odd"
# print("number is",even_or_odd("a"))   

# 4. Function to find the factorial of a number.
# def fact(a):
#     a=int(input("enter a value:"))
#     if a < 0:
#         return None

#     answer = 1
#     counter = 1
#     while counter <= a:
#         answer *= counter
#         counter += 1
#     return answer
# print("factorial is:",fact("a"))

# 5. Function to check whether a number is prime.
# def prime(a):
#     a=int(input("enter a value:"))
#     if a < 2:
#         return "not a prime number1"
#     divisor = 2
#     while divisor * divisor <= a:
#         if a % divisor == 0:
#             return "not a prime number"
#         divisor += 1
#     return "prime number"
# print("a is",prime("a"))

# 6. Function to reverse a number.
# def reverse_number(a):
#     a=int(input("enter a value:"))
#     reversed_number = 0
#     while a > 0:
#         digit = a % 10
#         reversed_number = reversed_number * 10 + digit
#         a //= 10
#     return reversed_number
# print("revese:",reverse_number("a"))

# 7. Function to find the sum of digits of a number.
# def sum_of_digits(a):
#     a=int(input("enter a value:"))
#     if a < 0:
#         a = -a

#     total = 0
#     while a > 0:
#         total += a % 10
#         a //= 10
#     return total
# print("sum is:",sum_of_digits("a"))


# 8. Function to check whether a string is a palindrome.
# def is_palindrome(text):
    #     text=(str(input("enter palindrome:")))
#     length = 0
#     for character in text:
#         length += 1

#     left = 0
#     right = length - 1
#     while left < right:
#         if text[left] != text[right]:
#             return "not palindrome"
#         left += 1
#         right -= 1
#     return "palindrome"
# print(is_palindrome("text"))

# 9. Function to calculate the power of a number.
# def calculate_power(base, exponent):
#     base=int(input("enter base value:"))
#     exponent=int(input("enter exponent value:"))
#     if base == 0 and exponent < 0:
#         return None

#     answer = 1
#     count = 0
#     while count < exponent:
#         answer *= base
#         count += 1

#     if exponent < 0:
#         return 1 / calculate_power(base, -exponent)
#     return answer
# print("power of number is:",calculate_power("base","exponent"))

# 10. Function to find the Fibonacci series.
# def fibonacci_series(terms):
#     terms=int(input("enter:"))
#     if terms < 0:
#         print("The number of terms cannot be negative.")
#         return

#     first = 0
#     second = 1
#     count = 0
#     print("Fibonacci series:", end=" ")
#     while count < terms:
#         if count > 0:
#             print(" ", end="")
#         print(first, end="")
#         first, second = second, first + second
#         count += 1
#     print()
# print(fibonacci_series("terms"))
