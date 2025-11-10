
---

````markdown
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

## ▶️ How to Run

To get this project running on your computer:

### Step 1: Clone this repository
```bash
git clone https://github.com/<your-username>/NOLAP-PAY.git
cd NOLAP-PAY
````

### Step 2: Run the Python file

```bash
python nolap_pay.py
```

### Step 3: Follow the on-screen instructions

You’ll be able to log in, create accounts, transfer money, buy airtime, check balances, and more.

---

## 💻 Example

```
---------WELCOME TO NOLAP PAY----------
--------------LOGIN PAGE---------------
Enter your phone number(10 digits): 0543402157
Enter your 4-digit PIN: ****
Login successful, Welcome, 0543402157!

-----------WELCOME TO NOLAP PAY(*1145#)-----------
1. Transfer Money
2. Buy Airtime (Self)
3. Withdraw & Deposit
4. Check Balance
5. Change PIN
0. Exit
```

---

## 👩🏽‍💻 Author

**Lordaria Azumah**
Final Bootcamp Project — Python Programming
GitHub: [https://github.com/<your-username>](https://github.com/<your-username>)

---

## 📜 License

Open source under the **MIT License**.
You can use or modify it for learning purposes.

---

## 💬 Note

This project was created to show my understanding of Python — especially using functions, loops, conditionals, and data structures to build something real and useful.

````

---

### ✅ What to Do Next:
1. Open your **project folder** in VS Code.  
2. Create a new file called **`README.md`**.  
3. Paste **everything above** into it.  
4. Replace `<your-username>` with your actual GitHub username.  
5. Save the file.  
6. Commit and push to GitHub:
   ```bash
   git add README.md
   git commit -m "Added project README"
   git push
````

Would you like me to write a short **GitHub project description + tags** (for your repo “About” section) too? It’ll make your project look more polished when people visit your repo.
