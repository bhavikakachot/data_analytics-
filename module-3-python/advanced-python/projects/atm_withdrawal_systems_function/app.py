import atm_logic

entered_pin=int(input("enter your pin:"))
if atm_logic.check_pin(entered_pin):
    while True:
        print("===================================")
        print("       ATM withdrwal APP           ")
        print("===================================")
        
        print("select : 1 for balance")
        print("select : 2 for withdrawal")
        print("select : 3 for deposit")
        print("select : 4 for new pin")
        print("select : 5 for exit")

        # select choice
        choice=int(input("enter your choice:"))
        if choice==1:
            atm_logic.check_balance(atm_logic.balance)

        elif choice==2:
            atm_logic.withdrawal(atm_logic.balance)

        elif choice==3:
            atm_logic.deposit(atm_logic.balance)
        elif choice==4:
            atm_logic.newpin(atm_logic.pin)

        elif choice==5:
            print("thanks for using ATM ::)")
            break