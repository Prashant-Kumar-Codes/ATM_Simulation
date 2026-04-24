from utils import bank_accounts

def deposit():
    account_number = int(input("Enter account number: "))
    
    if account_number in bank_accounts:
        
        amount = float(input("Enter deposit amount: "))
        bank_accounts[account_number]["balance"] += amount
        
        print(f"Deposited ${amount} into account {account_number}. New balance: ${bank_accounts[account_number]['balance']}")
        
    else:
        print("Account does not exist!")    