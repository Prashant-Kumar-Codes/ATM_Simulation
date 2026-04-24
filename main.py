# importing all the modules 
from create_account import create_account
from deposit import deposit
from check_balance import balance
from withdraw import withdraw
from delete_account import delete_account
from utils import bank_accounts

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


while True:		#For Continuous loop
    print("\n1. Create Account")
    print("2. Delete Account")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Check Balance")
    print("6. Exit\n")

    choice = input("Enter your choice: ").strip()    # For Choosing task to do
    print()
    
    if choice == '1':
        create_account()
        
    elif choice == '2':
        delete_account()
        
    elif choice == '3':
        deposit()
        
    elif choice == '4':
        withdraw()
        
    elif choice == '5':
        balance()
    
    elif choice == '6':
        break
    
    else:
        print('Wrong choice try again..')