from utils import bank_accounts

def delete_account():
    
    account_number = int(input("Enter account number: "))
    
    if account_number in bank_accounts:
        del bank_accounts[account_number]
        print(f"Account {account_number} deleted")
    else:
        print("Account does not exist!")