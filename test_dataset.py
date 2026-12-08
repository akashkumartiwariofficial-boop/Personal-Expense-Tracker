
from data_loader import load_from_csv
from data_processor import process_transactions
from calculations import (
    calculate_summary,
    calculate_category_expenses,
    calculate_monthly_summary
)
from insights import generate_insights

# 1. Load the imaginary user's financial data.
file_path = "../sample_data/financial_tracker_12_months_data.csv"

raw_data = load_from_csv(file_path)

# 2. Clean and validate the transactions.
data = process_transactions(raw_data)

# 3. Calculate financial summary.
summary = calculate_summary(data)

# 4. Calculate category-wise expenses.
categories = calculate_category_expenses(data)

# 5. Calculate monthly financial summary.
monthly = calculate_monthly_summary(data)

# 6. Generate financial insights.
insights = generate_insights(summary, categories)

# Display results.
print("\nTOTAL TRANSACTIONS:", len(data))

print("\nFINANCIAL SUMMARY:")
print(summary)

print("\nCATEGORY-WISE EXPENSES:")
print(categories)

print("\nMONTHLY SUMMARY:")
print(monthly)

print("\nFINANCIAL INSIGHTS:")
for insight in insights:
    print("-", insight)

