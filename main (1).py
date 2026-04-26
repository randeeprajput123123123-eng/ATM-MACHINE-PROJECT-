from auth import check_pin
from balance import show_balance
from deposit import deposit_money
from withdraw import withdraw_money


def atm():
    balance=100000
    if not check_pin():
        return
    while True:
        print("\n_____menu____")
        print("1.check Balance")
        print("2.deposite")
        print("3.withdraw")
        print("4.Exit")

        choice=input("enter your choice")
        if choice=='1':
            show_balance(balance)
        elif choice=='2':
            balance=deposit_money(balance)
        elif choice=='3':
            balance=withdraw_money(balance)
        elif choice=='4':
            print("cancel")
            print("\nthankyou")
            break
atm()


        



          



    
    
