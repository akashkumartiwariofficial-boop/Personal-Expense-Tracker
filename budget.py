import streamlit as st
import pandas as pd

from budget_db import (
    create_budget_table,
    save_budget,
    get_budgets,
    update_budget,
    delete_budget,
)


# Page settings
st.set_page_config(
    page_title="Budget Management",
    page_icon="💰",
    layout="wide",
)


# Create database table
create_budget_table()


def show_budget_page():

    st.title("💰 Budget Management")

    st.write(
        "Set your monthly budget and manage your spending."
    )

    # Available months
    months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]

    # Available categories
    categories = [
        "Food",
        "Travel",
        "Shopping",
        "Education",
        "Entertainment",
        "Other",
    ]

    # Select month
    month = st.selectbox(
        "Select Month",
        months,
    )

    st.divider()

    # Add budget
    st.subheader("➕ Set Your Budget")

    with st.form("budget_form"):

        category = st.selectbox(
            "Select Category",
            categories,
        )

        budget_amount = st.number_input(
            "Monthly Budget (₹)",
            min_value=1.0,
            value=1000.0,
            step=100.0,
        )

        save_button = st.form_submit_button(
            "Save Budget"
        )

        if save_button:

            save_budget(
                month,
                category,
                budget_amount,
            )

            st.success(
                f"{category} budget saved successfully!"
            )

    st.divider()

    # Show saved budgets
    st.subheader(f"📋 Saved Budgets — {month}")

    budgets = get_budgets(month)

    if budgets:

        df = pd.DataFrame(
            budgets,
            columns=[
                "Category",
                "Monthly Budget (₹)",
            ],
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
        )

        # Calculate total budget
        total_budget = sum(
            amount for category_name, amount in budgets
        )

        st.metric(
            "Total Monthly Budget",
            f"₹{total_budget:,.2f}",
        )

        st.divider()

        # Edit or delete budgets
        st.subheader("✏️ Edit or Delete Budget")

        for saved_category, saved_amount in budgets:

            with st.expander(
                f"{saved_category} — ₹{saved_amount:,.2f}"
            ):

                new_amount = st.number_input(
                    "New Monthly Budget (₹)",
                    min_value=1.0,
                    value=float(saved_amount),
                    step=100.0,
                    key=f"edit_{month}_{saved_category}",
                )

                col1, col2 = st.columns(2)

                with col1:

                    if st.button(
                        "Update Budget",
                        key=f"update_{month}_{saved_category}",
                    ):

                        update_budget(
                            month,
                            saved_category,
                            new_amount,
                        )

                        st.success(
                            "Budget updated successfully!"
                        )

                        st.rerun()

                with col2:

                    if st.button(
                        "Delete Budget",
                        key=f"delete_{month}_{saved_category}",
                    ):

                        delete_budget(
                            month,
                            saved_category,
                        )

                        st.success(
                            "Budget deleted successfully!"
                        )

                        st.rerun()

        st.divider()

        # Temporary spending input for testing
        st.subheader("📊 Budget Progress")

        st.caption(
            "Testing mode: spending is entered manually. "
            "It is not yet connected to actual transactions."
        )

        for saved_category, saved_amount in budgets:

            st.write(f"### {saved_category}")

            actual_spending = st.number_input(
                f"Enter spending for {saved_category} (₹)",
                min_value=0.0,
                value=0.0,
                step=100.0,
                key=f"spending_{month}_{saved_category}",
            )

            remaining = saved_amount - actual_spending

            percentage = (
                actual_spending / saved_amount
            ) * 100

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Budget",
                f"₹{saved_amount:,.2f}",
            )

            col2.metric(
                "Spent",
                f"₹{actual_spending:,.2f}",
            )

            col3.metric(
                "Remaining",
                f"₹{remaining:,.2f}",
            )

            st.progress(
                min(actual_spending / saved_amount, 1.0)
            )

            st.caption(
                f"{percentage:.1f}% of budget used"
            )

            if actual_spending > saved_amount:

                st.error("Budget exceeded!")

            elif percentage >= 80:

                st.warning(
                    "You have used at least 80% of your budget."
                )

            else:

                st.success(
                    "Spending is within budget."
                )

    else:

        st.info(
            "No budgets saved for this month yet. "
            "Add your first budget above."
        )


if __name__ == "__main__":
    show_budget_page()