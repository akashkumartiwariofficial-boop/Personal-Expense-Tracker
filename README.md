# 💰 Personal Expense Tracker

A Python-based personal finance web application built with **Streamlit**, **SQLite**, **Pandas**, and **Plotly**. It helps users record income and expenses, review spending patterns, set monthly category budgets, and import or export transactions as CSV files.

---

## ✨ Features

- **Dashboard:** View total income, total expenses, balance, transaction count, monthly charts, and category-wise expenses.
- **Transaction Management:** Add, view, edit, and delete income or expense records.
- **Analytics:** Explore income, expenses, net cash flow, savings rate, monthly trends, and spending categories.
- **Budget Management:** Set monthly category budgets and track actual spending.
- **CSV Import/Export:** Upload transaction CSV files and download saved transactions.
- **Local Database:** Store transactions and budgets using SQLite.

---

## 👥 Team Members and Responsibilities

The Personal Expense Tracker project is divided into five major roles. Each team member is responsible for developing and managing a specific part of the application.

### 1. Database and CSV Management

**Team Member:** Akash Kumar  
**Email:** akash_us2604cdh08@iitp.ac.in

**Main Responsibility:** Design and manage the database and CSV operations for the application.

**Tasks and Responsibilities:**

- Design the SQLite database and its tables.
- Define fields such as transaction ID, date, type, amount, category, payment method, and description.
- Write Python functions to insert, retrieve, update, and delete records.
- Implement CSV import and export.
- Validate imported data and handle missing or invalid values.
- Test that data remains saved after the application closes and reopens.

**Tools Used:** Python, SQL, SQLite, VS Code.

**Deliverable:** A working database module that other members can use without needing to write database queries themselves.

### 2. Transaction Management

**Team Member:** Akash Kumar  
**Email:** akash_us2603cdh07@iitp.ac.in

**Main Responsibility:** Build the part of the application through which users manage their income and expenses.

**Tasks and Responsibilities:**

- Create forms to add income and expense transactions.
- Allow users to view, edit, and delete transactions.
- Add filters for date, transaction type, category, and payment method.
- Validate inputs, such as positive amounts and valid dates.
- Display transactions in a readable table.
- Connect the transaction forms to Member 1's database functions.

**Tools Used:** Python, Streamlit, basic data validation.

**Deliverable:** A working transaction-management module connected to the database.

### 3. Data Analytics and Visualization

**Team Member:** Aman Kumar  
**Email:** aman_us2603cdh09@iitp.ac.in

**Main Responsibility:** Turn transaction records into meaningful financial information.

**Tasks and Responsibilities:**

- Calculate total income, total expenses, and net cash flow.
- Calculate category-wise spending and monthly totals.
- Create pie or bar charts for spending categories.
- Create monthly spending and income comparisons.
- Calculate savings rate where the underlying data makes it meaningful.
- Compare spending against previous periods and identify spending increases.
- Ensure charts and calculations update when filters or new transactions change.

**Tools Used:** Python, Pandas, Plotly, Streamlit.

**Deliverable:** An analytics module that produces correct financial summaries, charts, and comparisons.

### 4. Budget Management

**Team Member:** Amarjit Kumar  
**Email:** amarjit_us2604aih45@iitp.ac.in

**Main Responsibility:** Allow users to plan budgets and track whether they are overspending.

**Tasks and Responsibilities:**

- Let users set a monthly budget for each spending category.
- Save and retrieve budgets from the database.
- Calculate how much of each budget has been used and how much remains.
- Compare actual spending with planned budgets.
- Display warnings when spending approaches or exceeds a budget.
- Create budget progress indicators or comparison charts.
- Test edge cases, such as zero budgets and categories with no transactions.

**Tools Used:** Python, Streamlit, SQL/SQLite, basic calculations.

**Deliverable:** A working budget-management module integrated with the transaction database.

### 5. Dashboard, Integration and Testing

**Team Member:** Akash Kumar  
**Email:** akash_us2604aih05@iitp.ac.in

**Main Responsibility:** Bring the modules together into one usable web application.

**Tasks and Responsibilities:**

- Create the main dashboard and navigation.
- Organize pages or sections for transactions, analytics, and budgets.
- Connect the modules written by the other team members.
- Display summary metrics and the relevant charts on the dashboard.
- Test that forms, filters, database operations, and calculations work together.
- Resolve integration errors and help prepare the final demonstration.
- Maintain the README and coordinate Git/GitHub integration.

**Tools Used:** Python, Streamlit, VS Code, Git/GitHub, basic testing.

**Deliverable:** A functioning, integrated application with a clear user interface and tested workflows.

---

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web application interface |
| SQLite | Database |
| Pandas | Data handling |
| Plotly | Interactive charts |
| unittest | Automated testing |
| Git | Version control |
| GitHub | Team collaboration |
| VS Code | Development environment |

---

## 📁 Project Structure

```text
Personal_Expense_Tracker_VSCode/
│
├── app.py
├── db.py
├── requirements.txt
├── README.md
│
├── Analytics/
│   ├── analytics_dashboard.py
│   ├── calculations.py
│   ├── comparison.py
│   ├── config.py
│   ├── data_loader.py
│   ├── data_processor.py
│   ├── insights.py
│   └── visualizations.py
│
├── test/
├── tests/
│   └── test_db.py
│
├── sample_data/
└── team_source_reference/
```

The `data/expense_tracker.db` database is created automatically when the application starts.

**Important:** Keep the folder name exactly `Analytics` with a capital A because the test modules import it using that name.

---

## 🚀 Installation and Setup

### 1. Extract the Project

Extract the ZIP file and open the `Personal_Expense_Tracker_VSCode` folder in VS Code.

### 2. Create a Virtual Environment

**Windows PowerShell:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**Mac/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

---

## 🧪 Run Tests

### Analytics Tests — 32 Tests

```bash
python -m unittest discover -s test -v
```

### Database Tests — 12 Tests

```bash
python -m unittest discover -s tests -v
```

### Test Results

| Test Suite | Result |
|---|---:|
| Analytics Tests | 32 Passed |
| Database Tests | 12 Passed |
| **Total** | **44 Passed** |

Both test suites were executed successfully against this project package.

---

## 📊 Standalone Analytics Dashboard

To run the separate Analytics dashboard:

```bash
python -m streamlit run Analytics/analytics_dashboard.py
```

This dashboard uses the sample dataset located in:

```text
sample_data/financial_tracker_12_months_data.csv
```

The main application's Analytics page uses actual transactions stored in SQLite.

---

## 📄 CSV Import Format

The application supports CSV-based transaction import and export.

**Required Columns:**

- `date`
- `type`
- `amount`
- `category`

**Optional Columns:**

- `payment_method`
- `description`

**Example CSV:**

```csv
date,type,amount,category,payment_method,description
2026-11-01,Expense,250,Food,UPI,Lunch
2026-11-02,Income,12000,Other,Bank Transfer,Allowance
```

Imported records should be validated before being saved to the database.

---

## 🗄️ Database

The application uses SQLite through `db.py`.

**Database Location:**

```text
data/expense_tracker.db
```

It stores transaction and budget records locally. The database is created automatically when the application initializes.

---

## 🌐 Hosting and Deployment

This is a Python Streamlit application, not a static HTML website.

It cannot run directly on static hosting such as Netlify by simply uploading the ZIP file.

For online deployment, use a hosting service that supports running Python/Streamlit applications, such as:

- Streamlit Community Cloud
- Render
- Railway

Persistent storage is also required to preserve the local SQLite database across application restarts and deployments.

**Important:** The current project is designed as a local single-user application and does not include a complete login or authentication system.

---

## ⚠️ Important Notes

- Run the integrated application using `python -m streamlit run app.py`.
- Run all commands from the project folder.
- Do not change the capitalization of `Analytics/`.
- The main application uses SQLite for transaction storage.
- Original team source materials are preserved in `team_source_reference/`.
- Install all required dependencies before running the project.
- Run the automated tests after making significant code changes.

---

## 🎯 Project Goal

The main goal of Personal Expense Tracker is to make personal financial management easier through transaction tracking, data analytics, interactive visualizations, and budget monitoring.

The project combines database management, transaction handling, financial analytics, budget management, and dashboard integration into one application.

---

**Personal Expense Tracker**

*Track Income. Manage Expenses. Analyze Spending. Control Your Budget.*


WEB LINK = https://personal-expense-trackergit-yl3zayqb3abdugdmcmgwut.streamlit.app/


<img width="1802" height="850" alt="image" src="https://github.com/user-attachments/assets/11311fce-4af0-4a54-9c82-e73b6efa8b44" />
<img width="1915" height="897" alt="image" src="https://github.com/user-attachments/assets/c43fa78b-e7eb-4a14-b63b-e7079b1457fd" />
<img width="1887" height="892" alt="image" src="https://github.com/user-attachments/assets/a00dc49a-86b7-4cd2-9b97-761cd4594771" />
<img width="1907" height="897" alt="image" src="https://github.com/user-attachments/assets/68a6eb14-edc0-4397-aadb-2f338912ee84" />
<img width="1906" height="892" alt="image" src="https://github.com/user-attachments/assets/3fc6f1db-0bd3-4749-9c6b-65686a53e342" />




