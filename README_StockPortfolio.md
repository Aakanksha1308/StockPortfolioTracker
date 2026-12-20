# 📊 Stock Portfolio Tracker

### 💻 CodeAlpha Python Internship | Task 2

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Stock%20Portfolio%20Tracker-success)
![Level](https://img.shields.io/badge/Level-Beginner-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

> A simple Python project to calculate and track stock portfolio investments using predefined stock prices.

---

## 👋 About This Project

Hello! 👩‍💻

This is my **Stock Portfolio Tracker**, developed as part of **Task 2 of my CodeAlpha Python Programming Internship**.

The main idea behind this project was to build a simple program that calculates the total investment value of multiple stocks using Python.

Through this project, I practised working with dictionaries, loops, conditional statements, user input, basic calculations and file handling.

The program allows users to enter stock symbols and quantities, calculates the investment value of each stock, and displays a complete portfolio summary.

I also added an option to save the portfolio summary in a text file.

**My goal was to keep the project simple, beginner-friendly and easy to use while applying the Python concepts I have learned.**

---

## ✨ Features

Here are the main things this project can do:

- 📌 **Predefined Stock Prices** – Stores stock symbols and prices using a Python dictionary.
- 📥 **Multiple Stock Entries** – Allows users to add multiple stocks to their portfolio.
- 🔍 **Stock Validation** – Checks whether the entered stock symbol is available.
- ✅ **Quantity Validation** – Accepts only positive whole numbers.
- 🧮 **Investment Calculation** – Calculates the investment value of each stock.
- 💰 **Total Investment** – Calculates the total value of the complete portfolio.
- 📋 **Portfolio Summary** – Displays stock symbol, price, quantity and individual investment value.
- 💾 **Save Portfolio** – Allows users to save their portfolio summary in a `portfolio.txt` file.
- 🔄 **Simple User Interaction** – Users can type `DONE` whenever they want to finish entering stocks.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| Visual Studio Code | Code editor |
| Git & GitHub | Project version control and hosting |

**No external libraries, APIs or databases are used.** This project is built entirely with Python's built-in features.

---

## 🧠 Python Concepts I Used

While developing this project, I worked with the following concepts:

| Python Concept | How I Used It |
|---|---|
| Dictionaries | To store stock symbols and prices |
| Variables | To store user inputs and calculations |
| Input / Output | To interact with users |
| While Loop | To accept multiple stock entries |
| For Loop | To display available stocks and portfolio details |
| Conditional Statements | To validate stock symbols and quantities |
| Type Conversion | To convert quantity input into integers |
| String Methods | To handle uppercase input and remove extra spaces |
| Arithmetic Operators | To calculate investment values |
| File Handling | To save portfolio details in a text file |

---

## 📈 Available Stocks & Prices

The program uses the following predefined stock prices:

| Stock Symbol | Stock Price |
|---|---:|
| AAPL | $180 |
| TSLA | $250 |
| GOOGL | $140 |
| MSFT | $420 |
| AMZN | $190 |

*Note: These are manually defined example prices for this project. They are not live stock market prices.*

---

## ⚙️ How It Works

The program follows a simple process:

1. Displays the available stock symbols and their prices.
2. Asks the user to enter a stock symbol.
3. Checks whether the stock symbol exists.
4. Asks for the quantity of shares.
5. Validates the quantity to ensure it is a positive whole number.
6. Calculates the investment value for each stock.
7. Allows the user to add more stocks.
8. Displays the complete portfolio summary when the user enters `DONE`.
9. Gives the user an option to save the summary in a text file.

### 🧮 Investment Formula

The investment value is calculated using:

**Investment Value = Stock Price × Quantity**

For example:

- Stock: AAPL
- Price: $180
- Quantity: 5

Calculation:

`180 × 5 = $900`

The total portfolio investment is calculated by adding the individual investment values of all entered stocks.

---

## 🚀 Getting Started

Want to run this project on your computer? Follow these simple steps!

### 1️⃣ Install Python

Download Python 3 from the official website:

👉 https://www.python.org/downloads/

### 2️⃣ Clone the Repository

Open your terminal and run:

```bash
git clone YOUR_REPOSITORY_URL
```

### 3️⃣ Open the Project Folder

```bash
cd StockPortfolioTracker
```

### 4️⃣ Run the Python Program

```bash
python stock_portfolio.py
```

For Windows, you can also use:

```bash
py stock_portfolio.py
```

That's it! 🎉 Your Stock Portfolio Tracker is ready to use.

---

## 💻 Sample Output

Here is an example of how the program works:

```text
====================================
       STOCK PORTFOLIO TRACKER
====================================

Enter stock symbol: AAPL
Enter quantity: 5

5 shares of AAPL added successfully.

Enter stock symbol: TSLA
Enter quantity: 2

2 shares of TSLA added successfully.

Enter stock symbol: GOOGL
Enter quantity: 3

3 shares of GOOGL added successfully.

Enter stock symbol: DONE

====================================
         PORTFOLIO SUMMARY
====================================

Stock     Price       Quantity    Investment
--------------------------------------------------
AAPL      $180        5           $900
TSLA      $250        2           $500
GOOGL     $140        3           $420
--------------------------------------------------

Total Portfolio Investment: $1820

Do you want to save the portfolio? (yes/no): yes

Portfolio saved successfully in portfolio.txt!

Thank you for using Stock Portfolio Tracker!
```

---

## 📁 Project Structure

```text
StockPortfolioTracker/
│
├── stock_portfolio.py    # Main Python program
├── README.md             # Project documentation
└── portfolio.txt         # Saved portfolio summary (generated when needed)
```

---

## ⚠️ Project Limitations

- Stock prices are manually predefined in the program.
- The application does not use live stock market data.
- No external APIs or databases are connected.
- The project uses Python built-in features only.
- It is an educational project, not a real-time investment tracking application.

---

## 🎯 What I Learned

Working on this project helped me understand how basic Python concepts can be combined to create a useful application.

Some things I practised during development:

- Working with Python dictionaries.
- Taking and validating user input.
- Using loops to handle multiple entries.
- Performing calculations using user-provided data.
- Saving information using file handling.
- Organizing code into clear and understandable sections.

This project was a good opportunity to practise my Python fundamentals and gain more confidence in building small applications.

---

## 🙌 Acknowledgement

I developed this project as part of the **CodeAlpha Python Programming Internship – Task 2**.

Thank you, CodeAlpha, for providing an opportunity to practise Python programming through hands-on projects.

---

### 💙 Made with Python

*Learning, building and improving one project at a time!*

⭐ If you find this project interesting, feel free to explore the code and share your feedback.