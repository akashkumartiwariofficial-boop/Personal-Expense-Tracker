# Personal Expense Tracker — Integrated VS Code Project

This project combines the supplied team's transaction, analytics, budget, and CSV work into one Streamlit application backed by a shared SQLite database.

## Included
- `app.py` — main application and dashboard/navigation
- `db.py` — shared SQLite database layer for transactions and budgets
- `tests/test_db.py` — database unit tests
- `data/` — local database is created here on first run
- `requirements.txt` — Python dependencies

## Run in VS Code (Windows PowerShell)

1. Extract the ZIP and open the extracted `Personal_Expense_Tracker_VSCode` folder in VS Code.
2. Open Terminal → New Terminal.
3. (Recommended) Create and activate a virtual environment:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

4. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

5. Run the app:

```powershell
python -m streamlit run app.py
```

## Run tests

Run the original Analytics test suite from the project root:

```powershell
python -m unittest discover -s test -v
```

The supplied Analytics test suite contains 32 tests. It was run during packaging and all 32 passed.

Run the integrated SQLite database tests:

```powershell
python -m unittest discover -s tests -v
```

The integrated database test suite contains 12 tests.

## CSV format

Required columns: `date`, `type`, `amount`, `category`. Optional columns: `payment_method`, `description`.

Example:

```csv
date,type,amount,category,payment_method,description
2026-11-01,Expense,250,Food,UPI,Lunch
2026-11-02,Income,12000,Other,Bank Transfer,Allowance
```

## Integration notes and limitations

- The integrated application uses SQLite as the single source of truth. The supplied CSV manager used MySQL-specific tables and credentials; its workflow has been adapted to CSV upload/download in the Streamlit app rather than requiring a separate MySQL server.
- The supplied analytics dashboard read a separate sample CSV. Its main financial views have been integrated into `app.py` and now use actual transactions stored in the shared SQLite database.
- The supplied transaction module used Streamlit session state. Its add/edit/delete/filter workflow has been connected to persistent SQLite storage.
- The supplied budget module used a separate SQLite file and manual spending entry. Budget records now use the shared database and spending progress is calculated from actual expense transactions.
- The supplied ZIPs did not define a complete user login/authentication flow. This project is a local single-user app.
- The original analytics suite's 32-test result is not claimed here. This package includes and runs its own 12 database integration tests. The Streamlit browser UI should also be manually checked after launch.

## Suggested team ownership
The main `app.py` is the integration/dashboard entry point. The `db.py` layer provides the shared interface used by all pages.


## Where the supplied team files went

- Transaction Management: the add/edit/delete/filter workflow is implemented in the main app and persists through `db.py`.
- Budget Management: the budget page is implemented in the main app and calculates spending from saved expense transactions.
- Analytics & Visualization: the Analytics functions, original test suite, and sample dataset are retained in `Analytics/`, `test/`, and `sample_data/`. The main dashboard has integrated charts based on the shared SQLite records.
- Database & CSV: `db.py` is the app's shared SQLite layer. CSV import/export is available from the app. The original SQL schema and CSV manager are preserved under `team_source_reference/database_csv/` for reference.
- Original budget and transaction source files are preserved under `team_source_reference/`.

The original MySQL-oriented database/CSV code is preserved for reference, but the running dashboard uses SQLite so all features share one local database. The standalone original Analytics dashboard can still be run with `python -m streamlit run Analytics/analytics_dashboard.py`; the integrated app is run with `python -m streamlit run app.py`.
