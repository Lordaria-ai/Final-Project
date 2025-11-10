# 💳 NOLAP PAY — Mobile Money Simulation System (Python)

This is my final bootcamp project — **NOLAP PAY**, a simple mobile money system built with Python.  
It lets users create accounts, log in, send money, withdraw or deposit cash, buy airtime, check balances, and change PINs — all using the console.

---

## ⚡ What It Can Do

### 🔐 Login & Account Creation
- Create a new account if you’re not registered.
- Login securely using a 4-digit PIN.
- Only accepts valid 10-digit phone numbers.

### 💸 Send Money
- Transfer money to other registered users.
- Small transaction fee (0.75% capped at GHS 15).
- Confirms PIN before completing the transfer.

### ☎️ Buy Airtime
- Buy airtime for your own number easily.
- Checks your balance before confirming.

### 💰 Withdraw or Deposit
- Withdraw cash (1% fee capped at GHS 20).
- Deposit any amount into your account.
- Gives you a random token when withdrawing.

### 📊 Check Balance
- View your account balance securely.

### 🔄 Change PIN
- Change your PIN anytime after confirming your old one.

---

## 🧠 How It Works

1. Run the program in your terminal.  
2. Enter your 10-digit phone number.  
3. If your number exists → log in with your PIN.  
4. If not → create a new account.  
5. After logging in, you’ll see a main menu with:
   - Transfer Money  
   - Buy Airtime  
   - Withdraw & Deposit  
   - Check Balance  
   - Change PIN  
   - Exit  

---

## 💵 Fees

| Type | Rate | Max Fee |
|------|------|----------|
| Transfer | 0.75% | GHS 15.00 |
| Withdrawal | 1% | GHS 20.00 |
| Deposit | Free | — |

---

## 🧰 What I Used

- **Python 3.x**
- Built-in libraries:
  - `getpass` (for hiding PIN input)
  - `random` (for generating withdrawal tokens)
- Concepts used:
  - Functions
  - Loops
  - Conditionals
  - Dictionaries
  - Error handling

---


