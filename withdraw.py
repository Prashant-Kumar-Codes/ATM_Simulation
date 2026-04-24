from utils import bank_accounts

def withdraw():
    
    account_number = int(input("Enter account number: "))
    
    if account_number in bank_accounts:
        amount = float(input("Enter withdrawal amount: "))
        
        if amount > bank_accounts[account_number]["balance"]:
            print("Insufficient funds!")
            
        else:
            bank_accounts[account_number]["balance"] -= amount
            
            print(f"Withdrew ${amount} from account {account_number}. New balance: ${bank_accounts[account_number]['balance']}")
            
    else:
        print("Account does not exist!")