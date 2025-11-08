#GLOBAL DATADASE
import getpass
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
            break
    
        user_database[phone] = {"pin": pin, "balance": 0.00}
        print(f"Account created successfully for {phone}. You can log in now.")
        return 
create_account()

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
        else:
            print("Invalid PIN. Please try again.")
login()
           


