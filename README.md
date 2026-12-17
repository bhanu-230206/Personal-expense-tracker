# Personal Expense Tracker 💰

A simple and user-friendly web application built with Python and Streamlit to manage and track daily expenses.

## 📌 Project Description

Personal Expense Tracker helps you record daily expenses, store them in a SQLite database, and monitor your spending through summaries and a category-wise chart.

## ✨ Features

- Add expenses with date, category, description and amount
- Validate amounts before saving
- Store records in a SQLite database
- View total expenditure
- View complete expense history
- Visualize category-wise spending with a bar chart

## 📸 Screenshots

### 1. Expense Entry Form
![Expense Entry Form](expense-form.png)

### 2. Expense Summary
![Expense Summary](expense-summary.png)

### 3. Expense History
![Expense History](expense-history.png)

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas

## 📂 Project Structure

```text
Personal-expense-tracker/
├── app.py
├── requirements.txt
├── expense-form.png
├── expense-summary.png
├── expense-history.png
└── README.md
```

## ⚙️ Installation and Setup

**Prerequisite:** Python 3 and Git installed.

1. Clone the repository:

   ```bash
   git clone https://github.com/bhanu-230206/Personal-expense-tracker.git
   ```

2. Open the project folder:

   ```bash
   cd Personal-expense-tracker
   ```

3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

## 🗄️ Database

SQLite stores each expense's date, category, description and amount. The database table is created automatically when the application runs.

## 👩‍💻 Author

**Bhanu**
GitHub: [bhanu-230206](https://github.com/bhanu-230206)
