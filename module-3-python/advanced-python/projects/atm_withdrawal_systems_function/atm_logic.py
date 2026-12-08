# banks atm with drwal systems
balance=10000
pin=1234

def check_pin(entered_pin):
    if entered_pin==pin:
        return True
    else:
        return False

def check_balance(balance):
    print("your bank balance is:",balance)

def withdrawal(balance):
    amount=int(input("enter withdrawal amount:"))
    if amount <= 0:
        print("invalid withdrawal amount")
    elif amount > balance:
        print("insufficient balance,try agin")
    else:
        balance -= amount
        print("after withdrawal,remaining balance is:",balance)
    return balance

def deposit(balance):
    amount = int(input("Enter deposit amount: "))

    if amount <= 0:
        print("Invalid deposit amount")

    elif amount > 50000:
        print("Daily deposit limit is only 50,000")

    else:
        balance += amount
        print("After deposit, your balance is:", balance)

    return balance

def newpin(pin):
    new_pin=int(input("enter new pin:"))
    if new_pin != pin:
        pin=new_pin
        print("your new pin is:",pin)
    else:
        print("new pin is not same as old pin")