#GLOBAL DATADASE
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

#MAIN MENU
def login():
    print("\n---------WELCOME TO NOLAP PAY----------")
    while True:
        phone = input("Enter your phone number(10 digits): ")
        if phone in user_database:
            break
        else:
            print("Invalid phone number.Please try again.")
        if phone in user_database:
            pin = input("Enter your 4-digit PIN: ")
            if pin == user_database[phone]["pin"]:
                current_user_phone = phone
                print(f"Login successfull, Welcome, {phone}!")
                main_menu
            else:
                print("Invalid PIN. Please try again.")
        else:
            create_account = input("Phone number not found. Do you want to create a new account? (yes/no): ").lower()
            if create_account == "yes":
                create_account()
            else:
                print("Please try loggin in again.")
