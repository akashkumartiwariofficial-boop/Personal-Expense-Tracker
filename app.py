"""Main Streamlit application: dashboard, transactions, analytics, budgets and CSV."""
from datetime import date
from pathlib import Path
import io
import pandas as pd
import plotly.express as px
import streamlit as st
import db

st.set_page_config(page_title="Personal Expense Tracker", page_icon="💰", layout="wide")
db.init_db()

CATEGORIES = ["Food", "Travel", "Shopping", "Education", "Entertainment", "Bills", "Health", "Other"]
PAYMENTS = ["Cash", "UPI", "Card", "Bank Transfer", "Other"]

def get_frame():
    rows = db.list_transactions()
    columns = ["id","transaction_date","transaction_type","amount","category","payment_method","description"]
    frame = pd.DataFrame(rows, columns=columns)
    if not frame.empty:
        frame["transaction_date"] = pd.to_datetime(frame["transaction_date"], errors="coerce")
        frame["amount"] = pd.to_numeric(frame["amount"], errors="coerce").fillna(0)
    return frame

def dashboard():
    st.title("💰 Personal Expense Tracker")
    st.caption("Your income, expenses, budgets and financial insights in one place.")
    df = get_frame()
    if df.empty:
        st.info("No transactions yet. Open **Transactions** from the sidebar to add your first entry.")
        return
    start, end = st.columns(2)
    min_date, max_date = df.transaction_date.min().date(), df.transaction_date.max().date()
    date_range = st.date_input("Dashboard date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        filtered = df[df.transaction_date.dt.date.between(date_range[0], date_range[1])]
    else:
        filtered = df
    income = filtered.loc[filtered.transaction_type == "Income", "amount"].sum()
    expenses = filtered.loc[filtered.transaction_type == "Expense", "amount"].sum()
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Income", f"₹{income:,.2f}")
    c2.metric("Total Expenses", f"₹{expenses:,.2f}")
    c3.metric("Balance", f"₹{income-expenses:,.2f}")
    c4.metric("Transactions", f"{len(filtered)}")
    if filtered.empty:
        st.warning("No records in the selected date range.")
        return
    monthly = filtered.assign(month=filtered.transaction_date.dt.to_period("M").astype(str)).pivot_table(
        index="month", columns="transaction_type", values="amount", aggfunc="sum", fill_value=0).reset_index()
    for col in ["Income", "Expense"]:
        if col not in monthly: monthly[col] = 0
    left,right = st.columns(2)
    with left:
        st.subheader("Monthly income vs expenses")
        st.plotly_chart(px.bar(monthly, x="month", y=["Income","Expense"], barmode="group"), use_container_width=True)
    with right:
        st.subheader("Expense by category")
        cats = filtered[filtered.transaction_type=="Expense"].groupby("category", as_index=False).amount.sum()
        if not cats.empty: st.plotly_chart(px.pie(cats, names="category", values="amount", hole=.35), use_container_width=True)
        else: st.info("No expenses in this period.")
    st.subheader("Recent transactions")
    st.dataframe(filtered.sort_values("transaction_date", ascending=False), use_container_width=True, hide_index=True)

def transactions_page():
    st.title("🧾 Transaction Management")
    with st.expander("➕ Add transaction", expanded=True):
        with st.form("add_tx", clear_on_submit=True):
            a,b = st.columns(2)
            tx_date = a.date_input("Date", value=date.today())
            tx_type = b.selectbox("Type", ["Expense","Income"])
            amount = a.number_input("Amount (₹)", min_value=0.01, value=100.0, step=50.0)
            category = b.selectbox("Category", CATEGORIES)
            payment = a.selectbox("Payment method", PAYMENTS)
            description = b.text_input("Description")
            if st.form_submit_button("Save transaction"):
                db.add_transaction(tx_date, tx_type, amount, category, payment, description)
                st.success("Transaction saved in SQLite.")
                st.rerun()
    df = get_frame()
    st.subheader("Transaction history")
    if df.empty:
        st.info("No transactions found.")
        return
    f1,f2,f3 = st.columns(3)
    type_filter = f1.selectbox("Type filter", ["All","Income","Expense"])
    category_filter = f2.selectbox("Category filter", ["All"] + sorted(df.category.unique().tolist()))
    search = f3.text_input("Search description")
    view = df.copy()
    if type_filter != "All": view = view[view.transaction_type == type_filter]
    if category_filter != "All": view = view[view.category == category_filter]
    if search: view = view[view.description.str.contains(search, case=False, na=False)]
    st.dataframe(view, use_container_width=True, hide_index=True)
    options = {f"#{r.id} | {r.transaction_date.date()} | {r.transaction_type} | ₹{r.amount:.2f}": int(r.id) for r in df.itertuples()}
    selected_label = st.selectbox("Select a transaction to edit or delete", list(options))
    txid = options[selected_label]
    record = next(x for x in db.list_transactions() if x["id"] == txid)
    with st.expander("✏️ Edit selected transaction"):
        with st.form("edit_tx"):
            d1,d2 = st.columns(2)
            new_date = d1.date_input("Date", value=date.fromisoformat(record["transaction_date"]))
            new_type = d2.selectbox("Type", ["Expense","Income"], index=["Expense","Income"].index(record["transaction_type"]))
            new_amount = d1.number_input("Amount", min_value=0.01, value=float(record["amount"]))
            new_category = d2.selectbox("Category", sorted(set(CATEGORIES+[record["category"]])), index=sorted(set(CATEGORIES+[record["category"]])).index(record["category"]))
            new_payment = d1.selectbox("Payment method", sorted(set(PAYMENTS+[record["payment_method"]])), index=sorted(set(PAYMENTS+[record["payment_method"]])).index(record["payment_method"]))
            new_desc = d2.text_input("Description", value=record["description"])
            if st.form_submit_button("Update transaction"):
                db.update_transaction(txid,new_date,new_type,new_amount,new_category,new_payment,new_desc)
                st.success("Transaction updated.")
                st.rerun()
    if st.button("🗑️ Delete selected transaction"):
        db.delete_transaction(txid)
        st.success("Transaction deleted.")
        st.rerun()

def analytics_page():
    st.title("📊 Analytics & Visualization")
    df = get_frame()
    if df.empty:
        st.info("Add transactions to see analytics.")
        return
    income = df[df.transaction_type=="Income"].amount.sum()
    expense = df[df.transaction_type=="Expense"].amount.sum()
    a,b,c = st.columns(3)
    a.metric("Income", f"₹{income:,.2f}")
    b.metric("Expenses", f"₹{expense:,.2f}")
    c.metric("Net cash flow", f"₹{income-expense:,.2f}")
    expenses = df[df.transaction_type=="Expense"]
    if not expenses.empty:
        st.subheader("Category-wise expenses")
        cats = expenses.groupby("category",as_index=False).amount.sum().sort_values("amount",ascending=False)
        st.plotly_chart(px.bar(cats,x="category",y="amount",title="Expenses by category"),use_container_width=True)
    monthly = df.assign(month=df.transaction_date.dt.to_period("M").astype(str)).pivot_table(
        index="month",columns="transaction_type",values="amount",aggfunc="sum",fill_value=0).reset_index()
    for col in ["Income","Expense"]:
        if col not in monthly: monthly[col]=0
    monthly["Net cash flow"] = monthly["Income"]-monthly["Expense"]
    st.subheader("Monthly analysis")
    st.plotly_chart(px.line(monthly,x="month",y=["Income","Expense","Net cash flow"],markers=True),use_container_width=True)
    if income > 0: st.info(f"Savings rate: {((income-expense)/income)*100:.1f}%")
    if not expenses.empty:
        top = cats.iloc[0]
        st.write(f"Highest spending category: **{top['category']}** (₹{top['amount']:,.2f})")

def budget_page():
    st.title("🎯 Budget Management")
    month = st.selectbox("Select month", [f"{y}-{m:02d}" for y in [date.today().year-1,date.today().year,date.today().year+1] for m in range(1,13)], index=12+date.today().month-1)
    with st.form("budget_form"):
        x,y = st.columns(2)
        category = x.selectbox("Category", CATEGORIES)
        amount = y.number_input("Monthly budget (₹)", min_value=1.0, value=1000.0, step=100.0)
        if st.form_submit_button("Save budget"):
            db.save_budget(month,category,amount)
            st.success("Budget saved.")
            st.rerun()
    budgets = db.list_budgets(month)
    if not budgets:
        st.info("No budgets for this month.")
        return
    df = get_frame()
    st.subheader(f"Budget progress — {month}")
    for item in budgets:
        spent = 0.0
        if not df.empty:
            spent = df[(df.transaction_type=="Expense") & (df.category==item["category"]) &
                       (df.transaction_date.dt.strftime("%Y-%m")==month)].amount.sum()
        remaining = item["amount"]-spent
        cols=st.columns(3)
        cols[0].metric(f"{item['category']} budget",f"₹{item['amount']:,.2f}")
        cols[1].metric("Spent",f"₹{spent:,.2f}")
        cols[2].metric("Remaining",f"₹{remaining:,.2f}")
        st.progress(min(spent/item["amount"],1.0))
        if spent > item["amount"]: st.error("Budget exceeded.")
        elif spent >= .8*item["amount"]: st.warning("80% or more of this budget has been used.")
        if st.button(f"Delete {item['category']} budget", key=f"del_budget_{item['id']}"):
            db.delete_budget(item["id"])
            st.rerun()

def csv_page():
    st.title("📁 CSV Import / Export")
    df = get_frame()
    if not df.empty:
        export_df = df.rename(columns={"id":"transaction_id","transaction_date":"date","transaction_type":"type"})
        st.download_button("Download transactions CSV", export_df.to_csv(index=False).encode("utf-8"), "transactions.csv", "text/csv")
    else:
        st.info("No transactions to export yet.")
    st.markdown("CSV columns required: `date, type, amount, category, payment_method, description`.")
    uploaded = st.file_uploader("Upload transactions CSV", type=["csv"])
    if uploaded is not None:
        try:
            incoming = pd.read_csv(uploaded)
            required = {"date","type","amount","category"}
            missing = required - set(incoming.columns)
            if missing: st.error("Missing columns: " + ", ".join(sorted(missing)))
            else:
                if st.button("Import valid CSV rows"):
                    count=0
                    for row in incoming.to_dict("records"):
                        db.add_transaction(pd.to_datetime(row["date"], errors="raise").date(),
                            str(row["type"]).strip().title(), float(row["amount"]),
                            str(row["category"]).strip(), str(row.get("payment_method","Other")),
                            str(row.get("description","")))
                        count+=1
                    st.success(f"Imported {count} transactions.")
                    st.rerun()
        except Exception as exc:
            st.error(f"Could not read CSV: {exc}")

def main():
    page = st.sidebar.radio("Navigation", ["Dashboard","Transactions","Analytics","Budgets","CSV Import / Export"])
    if page=="Dashboard": dashboard()
    elif page=="Transactions": transactions_page()
    elif page=="Analytics": analytics_page()
    elif page=="Budgets": budget_page()
    else: csv_page()
    st.sidebar.caption("Data is stored locally in data/expense_tracker.db")

if __name__ == "__main__":
    main()
