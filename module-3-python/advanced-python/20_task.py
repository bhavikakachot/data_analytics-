# Level 1: Beginner (1–5)

### Q1. Even or Odd Counter
# - Take 10 numbers from the user.
# - Check whether each number is even or odd.
# - Count total even and odd numbers.
# - Display both counts.

# even_count=0
# odd_count=0
# for i in range(10):
#     num=int(input("enter a number:"))

#     if num %2 ==0:
#         even_count += 1
#     else:
#         odd_count +=1

# print("total even numbers:",even_count)
# print("total odd numbers:",odd_count)

### Q2. Positive, Negative and Zero Counter
# - Take 15 numbers from the user.
# - Count positive numbers, negative numbers, and zeros.
# - Display the count of each category.

# positive_count=0
# negative_count=0
# zero_count=0
# for i in range(15):
#     num=int(input("enter a number:"))
#     if num >0:
#         positive_count+=1
#     elif num < 0:
#         negative_count+=1
#     else:
#         zero_count+=1
# print("total positive numbers:",positive_count)
# print("total negative numbers:",negative_count)
# print("total zeros:", zero_count)

### Q3. Multiplication Table
# - Take a number from the user.
# - Print its multiplication table from 1 to 10.
# - Calculate the sum of all 10 multiplication results.        

# num=int(input("enter a number:"))
# total=0

# for i in range(1,11):
#     result=num *i
#     print(num,"x",i,"=",result)
#     total+= result
# print("sum of all results:",total)

### Q4. Sum of Digits
# - Take an integer from the user.
# - Calculate the sum of its digits using a while loop.
# - Display the final sum.

# num=int(input("enter a number:"))
# total=0

# while num >0:
#     digit= num %10
#     total += digit
#     num=num//10
# print("sum of digits:",total)

### Q5. Number Guessing Game
# - Store a secret number.
# - Allow the user to guess the number.
# - Display "Too High" if the guess is greater.
# - Display "Too Low" if the guess is smaller.
# - Stop when the correct number is guessed.

# sec_num=15
# while True:
#     num=int(input("guess a number:"))
#     if num > sec_num:
#         print("too high")
#     elif num < sec_num:
#         print("to low")
#     else:
#         print("correct")
#         break


# Level 2: Intermediate (6–10)

### Q6. Electricity Bill Calculator

# Calculate the electricity bill based on units consumed:
# - First 100 units: ₹5 per unit.
# - Next 100 units: ₹7 per unit.
# - Above 200 units: ₹10 per unit.
# Use conditional statements to calculate the total bill.

# unit_consumed=int(input("enter units:"))
# if unit_consumed <=100:
#     bill=unit_consumed *5
# elif unit_consumed <=200:
#     bill=(100*5)+(unit_consumed-100)*7
# else:
#     bill=(100*5)+(100*7)+(unit_consumed-200)*10
# print("total electricity bill:",bill)

### Q7. Prime Number Checker
# - Take a number from the user.
# - Check whether it is prime or not.
# - Use a loop to check divisibility.
# - Display the result.

# num=int(input("enter a number:"))
# if num <=1:
#     print("not a prime number")
# else:
#     for i in range(2,num):
#         if num %i ==0:
#             print("not a prime number:")
#             break
#     else:
#         print("prime number")

### Q8. Factorial Calculator
# - Take a number from the user.
# - Calculate its factorial using a loop.
# - Display the result.

# num=int(input("enter a number:"))
# fact=1

# for i in range(1,num+1):
#     fact=fact*i
# print("factorial:",fact)

### Q9. ATM Simulation

# Create a simple ATM program with the following options:

# 1. Check Balance
# 2. Deposit Money
# 3. Withdraw Money
# 4. Exit

# Requirements:
# - Use a while loop to display the menu repeatedly.
# - Use conditional statements for each option.
# - Do not allow withdrawals greater than the available balance.
# - Exit when the user selects option 4.
# banks atm with drwal systems

# balance=10000
# pin=1234

# entered_pin=int(input("enter your pin:"))
# if entered_pin==pin:
#     while True:
#         print("===================================")
#         print("       ATM withdrwal APP           ")
#         print("===================================")
        
#         print("select : 1 for balance")
#         print("select : 2 for deposit")
#         print("select : 3 for withdrawal")
#         print("select : 4 for exit")

#         # select choice
#         choice=int(input("enter your choice:"))
#         if choice==1:
#             print("your bank balance is:",balance)
#         elif choice==2:
#             amount=int(input("enter deposit amount:"))
#             if amount<=0:
#                 print("invalid deposit amount")
#             else:
#                 balance+=amount
#                 # balance=balance+amount
#                 print("after deposit your balance is:",balance)

#         elif choice==3:
#             amount=int(input("enter withdrwal amount:"))
#             if amount<=0:
#                 print("invalid withdrawal amount")
#             elif amount>balance:
#                 print("insufficecient balence try again")
#             else:
#                 balance-=amount
#                 # balance=balance-amount
#                 print("after withdrwal aremining amount is:",balance)

#         elif choice==5:
#             print("thanks for using ATM simulation  ::)")  
#             break     

### Q10. Student Grade Calculator
# - Take marks of 5 subjects.
# - Calculate total marks and percentage.
# - Assign grades using the following conditions:

# | Percentage | Grade |
# |---|---|
# | 90–100 | A+ |
# | 80–89 | A |
# | 70–79 | B |
# | 60–69 | C |
# | 40–59 | D |
# | Below 40 | Fail |
# Also check whether any subject has marks below 35.

# total=0
# fail=False
# for i in range(1,6):
#     marks=int(input(f"enter marks of subjects{i}:"))
#     total= total+marks
#     if marks <35:
#         fail=True
# percen=total/5
# print("total marks:",total)
# print("percentage:",percen,"%")

# if fail:
#     print("grade:fail")
# elif percen>=90:
#     print("grade:A+")
# elif percen >=80:
#     print("grade:A")
# elif percen >=70:
#     print("grade:B")
# elif percen >=60:
#     print("grade:C")
# elif percen >=40:
#     print("grade:D")
# else:
#     print("grade:fail")

# Level 3: Advanced (11–15)

### Q11. Palindrome Number
# - Take an integer from the user.
# - Reverse the number using a while loop.
# - Check whether the original and reversed numbers are equal.

# Example:
# Input: 121
# Output: Palindrome

# num=int(input("enter a number:"))
# original=num
# reverse=0

# while num >0:
#     digit=num%10
#     reverse=reverse*10+digit
#     num=num//10
# if original == reverse:
#     print("palindrome number")
# else:
#     print("not a palindrome number")

### Q12. Armstrong Number Checker
# - Take a number from the user.
# - Calculate the sum of each digit raised to the power of the number of digits.
# - Check whether the result equals the original number.

# Example:
# Input: 153
# Output: Armstrong Number

# num=int(input("enter a number:"))
# original=num
# temp=num
# count=0
# total=0

#count total digits
# while temp>0:
#     count+=1
#     temp=temp//10
# temp=num

# #calculate armstrong number
# while temp>0:
#     digit=temp%10
#     total+=digit**count
#     temp=temp//10
# if total==original:
#     print("armstrong number")
# else:
#     print("not a armstrong number")

### Q13. Fibonacci Series
# - Take the number of terms from the user.
# - Generate the Fibonacci series using a loop.
# - Display the series.

# Example:
# Input: 7
# Output: 0 1 1 2 3 5 8

# n=int(input("enter number of terms:"))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")

#     c=a+b
#     a=b
#     b=c

### Q14. Login Authentication System
# - Store a predefined username and password.
# - Ask the user to enter login credentials.
# - Allow a maximum of 3 attempts.
# - Display "Login Successful" if credentials are correct.
# - Display "Account Locked" after 3 incorrect attempts.

# username="abc"
# password=1234
# attempts=0

# while attempts<3:
#     enterd_user=input("enter a username:")
#     enterd_pass=int(input("enter a password:"))

#     if enterd_user == username and enterd_pass == password:
#         print("login successful")
#         break
#     else:
#         attempts+=1
#         print("incorrect username or password")
# if attempts ==3:
#     print("account locked")

### Q15. Find All Prime Numbers in a Range
# - Take a starting number and ending number.
# - Find all prime numbers within that range.
# - Count the total prime numbers.
# - Display all prime numbers and their count.

# start = int(input("Enter starting number: "))
# end = int(input("Enter ending number: "))

# count = 0

# for num in range(start, end + 1):

#     if num > 1:
#         for i in range(2, num):
#             if num % i == 0:
#                 break

#         else:
#             print(num, end=" ")
#             count += 1

# print("\nTotal Prime Numbers:", count)

# Level 4: Challenging (16–20)

### Q16. Pattern Printing Using Nested Loops

# Print the following pattern:

#     *
#     * *
#     * * *
#     * * * *
#     * * * * *

# Then print the reverse pattern:

#     * * * * *
#     * * * *
#     * * *
#     * *
#     *

# Increasing Pattern

# for i in range(1, 6):
#     for j in range(1, i + 1):
#         print("*", end=" ")
#     print()
# print()
# # Decreasing Pattern

# for i in range(5, 0, -1):
#     for j in range(1, i + 1):
#         print("*", end=" ")
#     print()

### Q17. Number Pattern Generator

# Print the following pattern:

#     1
#     1 2
#     1 2 3
#     1 2 3 4
#     1 2 3 4 5

# Then print:

#     1
#     2 2
#     3 3 3
#     4 4 4 4
#     5 5 5 5 5

# for i in range(1, 6):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()
# print()
# # Decreasing Pattern

# for i in range(5, 0, -1):
#     for j in range(1, i + 1):
#         print(i, end=" ")
#     print()

### Q18. Find the Second Largest Number
# - Take 10 numbers from the user.
# - Find the largest number.
# - Find the second-largest distinct number.
# - Do not use sort() or max().
# - Display both numbers.
# largest = float('-inf')
# second_largest = float('-inf')
# for i in range(10):
#     num=int(input("enter number:"))
#     if num >largest:
#         second_largest=largest
#         largest=num
#     elif num>second_largest and num !=largest:
#         second_largest=num
# if second_largest==float('-inf'):
#     print("second largest number does not exist")
# else:
#     print("largest number:",largest)
#     print("second largest number:",second_largest)

### Q19. Shopping Billing System

# Create a shopping billing system with the following requirements:
# - Display a menu of 5 products with their prices.
# - Allow customers to select products repeatedly.
# - Ask for product quantity.
# - Calculate the total price.
# - Apply discounts based on the total bill:

# | Total Bill | Discount |
# |---|---|
# | Below ₹1,000 | No discount |
# | ₹1,000–₹4,999 | 5% |
# | ₹5,000–₹9,999 | 10% |
# | ₹10,000 or above | 20% |

# - Display the final bill after discount.
# - Allow the customer to exit the shopping system.

# total=0
# while True:
#     print("\n------ SHOPPING MENU ------")
#     print("1. Mobile       - Rs. 15000")
#     print("2. Headphones   - Rs. 2000")
#     print("3. Keyboard     - Rs. 1000")
#     print("4. Mouse        - Rs. 500")
#     print("5. Charger      - Rs. 800")
#     print("6. exit")

#     choice= int(input("\nenter your choice:"))
#     if choice == 1:
#         price = 15000
#         product = "Mobile"

#     elif choice == 2:
#         price = 2000
#         product = "Headphones"

#     elif choice == 3:
#         price = 1000
#         product = "Keyboard"

#     elif choice == 4:
#         price = 500
#         product = "Mouse"

#     elif choice == 5:
#         price = 800
#         product = "Charger"
#     elif choice == 6:
#         break
#     else:
#         print("invalid choice!")
#         continue

#     quantity=int(input("enter quentity:"))
#     amount= price*quantity
#     total=total+amount
#     print(product,"total",amount)
# print("\n-----final bill-----------")
# print("total bill:",total)

# if total >= 10000:
#     discount = total * 20 / 100

# elif total >= 5000:
#     discount = total * 10 / 100

# elif total >= 1000:
#     discount = total * 5 / 100

# else:
#     discount = 0

# final_bill=total-discount

# print("discount:",discount)
# print("final bill:",final_bill)
# print("thank you for shopping")

### Q20. Mini Bank Management System

# Build a menu-driven banking application using loops and conditionals.

# Requirements:
# 1. Create an account with an initial balance.
# 2. Deposit money.
# 3. Withdraw money.
# 4. Check account balance.
# 5. Display transaction history (amount and transaction type).
# 6. Prevent withdrawal if the balance is insufficient.
# 7. Exit the application.

# Additional conditions:
# - Keep displaying the menu until the user exits.
# - Reject invalid menu choices.
# - Do not allow negative deposit or withdrawal amounts.

balance = 0
history = []
account_created = False

while True:
    print("\n====== BANK MANAGEMENT SYSTEM ======")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        if account_created == False:
            balance = float(input("Enter initial balance: "))

            if balance > 0:
                account_created = True
                history.append(("Account Created", balance))
                print("Account Created Successfully!")
            else:
                balance = 0
                print("Invalid Initial Balance!")

        else:
            print("Account Already Exists!")

    elif choice == 2:
        if account_created:
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                balance = balance + amount
                history.append(("Deposit", amount))
                print("Money Deposited Successfully!")
            else:
                print("Invalid Amount!")

        else:
            print("Please Create Account First!")

    elif choice == 3:
        if account_created:
            amount = float(input("Enter withdrawal amount: "))

            if amount > 0:
                if amount <= balance:
                    balance = balance - amount
                    history.append(("Withdraw", amount))
                    print("Money Withdrawn Successfully!")
                else:
                    print("Insufficient Balance!")

            else:
                print("Invalid Amount!")

        else:
            print("Please Create Account First!")

    elif choice == 4:
        if account_created:
            print("Available Balance:", balance)
        else:
            print("Please Create Account First!")

    elif choice == 5:
        if len(history) > 0:
            print("\n------ TRANSACTION HISTORY ------")

            for transaction in history:
                print(transaction[0], ":", transaction[1])

        else:
            print("No Transaction History!")

    elif choice == 6:
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid Choice! Please try again.")



        