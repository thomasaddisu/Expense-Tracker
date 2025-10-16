# 💰 Expense Tracker App

A simple **Python-based Expense Tracker** that helps you record incomes and expenses, view your transaction history, and automatically save all data.  
Built by **v_empire company (Thomas Addisu)**.

---

## 🧠 Features

✅ Add income with description  
✅ Add expenses with description  
✅ View full transaction history  
✅ Data automatically saved in a JSON file (`expenseTracker.json`)  
✅ Includes timestamp for each transaction  

---

## 🪶 How It Works

1. When you start the app, it loads existing transactions from `expenseTracker.json`.  
2. You can choose an option:
   - **1** → Add Income  
   - **2** → Add Expense  
   - **3** → View Expense History  
   - Any other key → Exit (data is automatically saved)

3. All transactions are safely stored in the file so you never lose your data.

---

## 📂 File Structure

```
ExpenseTracker/
├── expenseTracker.py
├── expenseTracker.json
└── README.md
```

---

## 🧾 Example Output

```
-------------------- Expense Tracker App by v_empire company --------------------
What do you want?
1 for Add Income
2 for Add Expense
3 to See Your History
Other key to Close
Enter your choice: 3

EXPENSE HISTORY
DESCRIPTION AMOUNT TIME

Salary 500 2025-10-15 17:30:02
Food -100 2025-10-15 18:12:40

CURRENT BALANCE: 400


💡 Note: This is **static output**. Run the program on your PC to interact with it.
```
---

## 🛠️ Requirements

- Python 3.x  
- No external libraries (uses only built-in modules like `datetime` and `json`)

---

## 🚀 Run the Program

```bash
python expenseTracker.py
```

## 👨‍💻 Author

- **v_empire company**  
- Created by **Thomas Addisu**  
- 📅 2025
