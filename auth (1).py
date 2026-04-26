def check_pin():
    print("welcome to State bank of india")
    print ("please insert your card")


    password=8265
    pin=int(input("enter the PIN"))
    
    if pin==password:
        print("LOGIN SUCCESFUL")
        return True
    else:
        print("\nWORNG PIN \n\nPLEASE TRY AGAIN")
        return False