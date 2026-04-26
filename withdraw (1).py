def withdraw_money(balance):
    amount=float(input("enetr the amount of withdrawing"))
    if amount>balance:
        print("insufficient balance")
    else:
        balance=balance-amount
        print("please wait...\n\n please collect your amount")
        return balance

       

                           

                 