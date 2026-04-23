import random   #<-----------I have used random for Generating random account number

'''Welcome to the Banking System Simulator!
In this simulator, you can:

- Create a new account
- Delete an existing account
- Deposit money into your account
- Withdraw money from your account
- Check your account balance

Once you've created an account, you'll have access to all these features with just one click!
Additionally, you can also view a list of all accounts created by other users.
Get started by selecting an option from the menu!'''


print("\tWelcome to Banking System Simulator!")
print("In this simulator, you can perform various banking operations:")


while True:															#<----------- For Continuous loop
    print("1. Create Account")
    print("2. Delete Account")
    print("3. Show all Bank Customers Account")
    print("4. Deposit")
    print("5. Withdraw")
    print("6. Check Balance")
    print("7. Exit")

    choice = input("Enter your choice: ").strip()    #<------For Choosing task to do

    if choice == '1':
        create_account()
        
    elif choice == '2':
        delete_account()
        
    elif choice == '3':
        show_all()
        
    elif choice == '4':
        deposit()
        
    elif choice == '5':
        withdraw()
        
    elif choice == '6':
        check_balance()
        
    elif choice == '7':
        break
    
    else:
        print('Wrong choice try again..')