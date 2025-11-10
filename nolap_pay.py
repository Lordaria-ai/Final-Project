#GLOBAL DATADASE
import getpass
import random
user_database = {
    "0543402157": {
        "pin": "2222",
        "balance": 15000.00
    },
    "0243988660": {
        "pin": "1234",
        "balance": 10000.00
    },
    "0244989678": {
        "pin": "1235",
        "balance": 5000.00
    }
}

current_user_phone = None

def confirm_phone(phone):
    return phone.isdigit() and len(phone) == 10
def confirm_pin(pin):
    return pin.isdigit() and len(pin) == 4
def transfer_fee(amount):
    fee = 0.0075 * amount
    return min(fee, 15.00)
def withdrawal_fee(amount):
    fee = 0.01 * amount
    return min(fee, 20.00)

def transfer_money():
    global user_database
    print("\n-----TRANSFER MONEY-----")
    sender_phone = current_user_phone
    while True:
        recipient_phone = input("Enter the recipient's phone number (10 digits): ")
        if not confirm_phone(recipient_phone):
            print("Invalid phone number or number format (Must be exactly 10 digits). Please try again.")
            continue
        if recipient_phone == sender_phone:
            print("You cannot transfer money to yourself. Please enter a different phone number to continue.")
            continue
        if recipient_phone not in user_database:
            print("The receiver or recipient is not a registered NOLAP PAY user. \n Please try again.")
            return
        break 
    while True:
        try:
            amount = float(input("Enter the amount to transfer: GHS "))
            if amount <= 0:
                print("Amount must be greater than zero. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a numeric value.")
    reference = input("Enter a reference for the transfer (e.g'Food'): ")
    fee = transfer_money(amount)
    total_deduction = amount + fee
    print("\n----------CONFIRMATION---------")
    print(f"Transfer GHS {amount} to {recipient_phone} for '{reference}'.")
    print(f"Fee: GHS {fee}. Total deduction: GHS {total_deduction}.")
    while True:
        confirm_pin = input("Enter your 4 digits PIN: ")
        if confirm_pin != user_database[sender_phone]["pin"]:
            print("Incorrect PIN. Transaction cancelled.")
            return
        if total_deduction > user_database[sender_phone]["balance"]:
            print("Insufficient balance. Transaction canelled.")
            return
        break
    user_database[sender_phone]["balance"] -= total_deduction
    user_database[recipient_phone]["balance"] += amount
    print("\n Transfer successful!")
    print(f"You transferred GHS {amount} to {recipient_phone}.")
    print(f'Yor new balance is GHS: {user_database[sender_phone]["balance"]}.')

def buy_airtime():
    global user_database
    print("\n-----BUY AIRTIME (SELF)-----")
    while True:
        try:
            amount = float(input("Enter the amount of airtime you want to buy: GHS"))
            if amount <= 0:
                print("Amount must be greater than Zero. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a numeric value.")
        print("\n----------CONFIRMATION-----------")
        print(f"Buy GHS {amount} airtime for yourself ({current_user_phone}).")
    while True:
        confirm_pin = input("Enter your 4-digit PIN: ")
        if confirm_pin != user_database[current_user_phone]["pin"]:
            print("Incorrect PIN. Transaction cancelled.")
            return
        if amount > user_database[current_user_phone]["balance"]:
            print("INSUFFICIENT BALANCE. TRASACTION CANCELLED.")
            return
        break
    user_database[current_user_phone]["balance"] -= amount
    print(f"You have succeffully purchased GHS {amount} airtime for yourself.")
    print("\nAirtime purchase successful!")

def withdrawal_and_deposit():
    global user_database
    user_phone = current_user_phone
    print("\n----------WITHDRAW & DEPOSIT---------")
    while True:
        print("1. Withdraw Cash")
        print("2. Deposit")
        print("0. Main Menu")
        choice = input("Enter your choice: ")
        if choice == "0":
            return
        elif choice == "1":
            while True:
                try:
                    amount = float(input("Enter amount you want to withdraw: GHS "))
                    if amount <= 0:
                        print("Amount must be greater than Zero. Please try again.")
                        continue
                    break
                except ValueError:
                    print("Invalid amount or number format. Please try again.")
            fee = withdrawal_fee(amount)
            total_deduction = amount + fee
            print("\n----------CONFIRMATION-----------")
            print(f"\nWithdraw GHS {amount}. Fee: GHS {fee}. Total: GHS {total_deduction}")
            pin_confirmation = input("Enter your PIN: ")
            if pin_confirmation != user_database[user_phone]["pin"]:
                print("Incorrect PIN. WITHDRAWAL CANCELLED!")
                return
            if total_deduction > user_database[user_phone]["balance"]:
                print("Iusufficient funds. WITHDRAWAL CANCELLED!")
                return
            user_database[user_phone]["balance"] -= total_deduction
            token = str(random.randint(100000, 999999))

            print("\n======WITHDRAWAL SUCCESSFUL======")
            print(f"Withdrawal token: {token}")
            print(f"You have succefully withdrawn: GHS {total_deduction} from your account.")
            print(f"Your new balance  is: GHS {user_database[user_phone]["balance"]}")


        elif choice == "2":
            while True:
                try:
                    amount = float(input("Enter amount you want to deposit into your account: GHS "))
                    if amount <= 0:
                        print("Amount must be greater than Zero. PLease try again.")
                        continue
                    break
                except ValueError:
                    print("Invalid amount or number format. Please try again.")
            print("-------------CONFIRMATION-------------")
            print(f"\nDeposit GHS {amount} into your account.")
            user_phone[user_phone]["balance"] += amount
            print("\n=======DEPOSIT SUCCESSFUL=======")
            print(f"You have successfully deposited GHS {amount} into your account.")
            print(f"Your new balance is: GHS {user_database[user_phone]["balance"]}.")
            return
        else:
            print("Invalid choice. Please try again.")


def check_balance():
    global user_database
    user_phone = current_user_phone
    print("-----------CHECK BALANCE-----------")
    balance = user_database[user_phone]["balance"]
    pin_confirmation = input("Enter your account PIN: ")
    if pin_confirmation != user_database[user_phone]["pin"]:
        print("Incorrect PIN. BALANCE CHECK FAILED!")
        return
    else:
        print(f"Your available balance is: GHS {balance}.")


def change_pin():
    global user_database
    user = current_user_phone
    print("----------CHANGE PIN-----------")
    old_pin = input("Enter your current PIN: ")
    if old_pin != user_database[user]["pin"]:
        print("Incorrect PIN. PIN CHANGE CANCELLED!")
        return
    while True:
        new_pin = input("Enter the New PIN you want to use: ")
        if not confirm_pin(new_pin):
            print("New PIN must be 4-digits. Please try again.")
            continue
        confirm_new_pin = input("Confirm your New PIN: ")
        if confirm_new_pin != new_pin:
            print("PIN does not match. Please try again.")
            continue
        break
    user_database[user]["pin"] = new_pin
    print("\n======PIN CHANGE SUCCESSFUL======")
    print("Your New PIN has been upgraded.")        
            

def main_menu():
    while True:
        print("\n-----------WELCOME TO NOLAP PAY(*1145#)-----------")
        print("1. Transfer Money")
        print("2. Buy Airtime (Self)")
        print("3. Withdraw & Deposit")
        print("4. Check Balance")
        print("5. Change PIN")
        print("0. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            transfer_money()
        elif choice == "2":
            buy_airtime()
        elif choice == "3":
            withdrawal_and_deposit()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            change_pin()
        elif choice == "0":
            print("\nThank you for using NoLAP pay. Goodbye and Have a great day(i.e That's if you are not)!")
            break
        else:
            print("Invalid choice. Please enter a number from 0 to 5.")

        
        

#CREATE ACCOUNT
def create_account():
    global user_database
    print("\n-----CREATE A NEW ACCOUNT-----")
    while True:
        phone =input("Enter a new phone number (10 digits): ")
        if confirm_phone(phone):
            if phone in user_database:
                print("Phone number already exists. Please try again.")
            else:
                break
        else:
            print("Invalid phone number. Please try again.")
    while True:
        pin = getpass.getpass("Set a 4-digit PIN for your account: ")
        if not confirm_pin(pin):
            print("PIN must be 4 digits. Please try again.")
            continue
        pin_confirmation = getpass.getpass("confirm your PIN: ")
        if pin != pin_confirmation:
            print("PINs do not match. Please try again.")
            continue
    
        user_database[phone] = {"pin": pin, "balance": 0.00}
        print(f"Account created successfully for {phone}. You can log in now.")
        login()
        return 


#MAIN MENU
def login():
    global current_user_phone
    print("\n---------WELCOME TO NOLAP PAY----------")
    print("\n--------------LOGIN PAGE---------------")
    while True:
        phone = input("Enter your phone number(10 digits): ")
        if phone in user_database:
            break
        else:
            if not confirm_phone(phone):
                print("Invalid phone number.Please try again.")
                continue
            create_account_choice = input("Phone number not found. Do you want to create a new account? (yes/no): ").lower()
            if create_account_choice == "yes":
                create_account()
                return
            else:
                print("Please try loggin in again.")
                continue
    while True:
        pin = input("Enter your 4-digit PIN: ")
        if pin == user_database[phone]["pin"]:
            global current_user_phone
            current_user_phone = phone
            print(f"Login successfull, Welcome, {phone}!")
            exit()
            main_menu()
        else:
            print("Invalid PIN. Please try again.")

           


