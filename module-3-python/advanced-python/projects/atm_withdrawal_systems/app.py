# banks atm with drwal systems
balance=10000
pin=1234

entered_pin=int(input("enter your pin:"))
if entered_pin==pin:
    while True:
        print("===================================")
        print("       ATM withdrwal APP           ")
        print("===================================")
        
        print("select : 1 for balance")
        print("select : 2 for withdrawal")
        print("select : 3 for deposit")
        print("select : 4 for change pin")
        print("select : 5 for exit")

        # select choice
        choice=int(input("enter your choice:"))
        if choice==1:
            print("your bank balance is:",balance)
        elif choice==2:
            amount=int(input("enter withdrwal amount:"))
            if amount<=0:
                print("invalid withdrawal amount")
            elif amount>balance:
                print("insufficecient balence try again")
            else:
                balance-=amount
                # balance=balance-amount
                print("after withdrwal aremining amount is:",balance)

        elif choice==3:
            amount=int(input("enter deposit amount:"))
            if amount<=0:
                print("invalid deposit amount")
            elif amount>50000:
                print("you can daily limit of deposit only 50k")
            else:
                balance+=amount
                # balance=balance+amount
                print("after deposit your balance is:",balance)
        elif choice==4:
            new_pin=int(input("enter new pin:"))
            if new_pin != pin:
                pin=new_pin
                print("your new pin is:",pin)
            else:
                print("new pin is not same as old pin")
            
        elif choice==5:
             print("thanks for using ATM  ::)")  
             break     
    