class createNewAccount:
    def __init__(self,accountOwnerName,adhaar_number,accountBalance = 0):
        self.accountOwnerName = accountOwnerName
        self.accountBalance = accountBalance
        self.adhaar_number = adhaar_number

    def withdraw(self,amount_entered):
        if(self.accountBalance >= amount_entered):
            self.accountBalance -= amount_entered
            print(amount_entered + "is Withdrawn through ATM")
        else:
            print("Insuffient Balance")    

    def deposit(self,amount_entered):
        self.accountBalance += amount_entered

BankAccounts = {}

print("Welcome to banking System")
print("1. Open a new Account")
print("2. Withdraw Money")
print("3. Deposit Money")
print("4. Check Customers & Balance")
print("5. Exit/Quit")
print("Enter the Choice Number: ")

user_input = int(input())

while(user_input != 5):
    print("Welcome to banking System")
    print("1. Open a new Account")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Check Customers & Balance")
    print("5. Exit/Quit")
    print("Enter the Choice Number: ")

    user_input = int(input())

    if(user_input == 1):
        print("Enter the Account Owner Name: ")
        accountOwner_name = input()
        print("Enter the Adhaar Number: ")
        adhaar_number = int(input())
        newAccount = createNewAccount(accountOwner_name,adhaar_number)
        BankAccounts[adhaar_number] = newAccount

    elif(user_input == 2):
        print("Enter the Adhaar Number: ")
        number_entered = int(input())
        print("Enter the Amount to WithDraw: ")
        amount_entered = int(input())
        is_account_in_set = number_entered in BankAccounts
        if(is_account_in_set):
            account = BankAccounts[number_entered]
            account.withdraw(amount_entered)
        else:
            print("Entered Adhaar Number is not registered.")

    elif(user_input == 3):
        print("Enter the Adhaar Number: ")
        number_entered = int(input())
        print("Enter the Amount to Deposit: ")
        amount_entered = int(input())
        is_account_in_set = number_entered in BankAccounts
        if(is_account_in_set):
            account = BankAccounts[number_entered]
            account.deposit(amount_entered)
        else:
            print("Entered Adhaar Number is not registered.")

    elif(user_input == 4):
        print("Enter the Adhaar Number: ")
        number_entered = int(input())
        is_account_in_set = number_entered in BankAccounts
        if(is_account_in_set):
            account = BankAccounts[number_entered]
            print("Customer's Name: " + account.accountOwnerName)
            print("Customer's Balance: " + str(account.accountBalance))
        else:
            print("Entered Adhaar Number is not registered.")
    elif(user_input == 5):
        print("Exiting the Program...")
        exit()