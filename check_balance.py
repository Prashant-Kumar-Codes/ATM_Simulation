from utils import bank_accounts

def balance():
    account_number = int(input("Enter account number: "))
    
    if account_number in bank_accounts:
        print(f"Account {account_number} balance: ${bank_accounts[account_number]['balance']}")
        
    else:
        print("Account does not exist!")