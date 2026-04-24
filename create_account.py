from utils import bank_accounts

def create_account():
    # taking required data from user to create an account
    if bank_accounts:
        account_number = max([i for i in bank_accounts]) + 1
    else:
        account_number = 1000001
    account_name = input("Enter account name: ")
    initial_balance = float(input("Enter initial balance (default=0): ") or 0)
    
    bank_accounts[account_number] = {"name": account_name, "balance": initial_balance}
    
    print(f"Account {account_number} created for {account_name} with initial balance ${initial_balance}")    