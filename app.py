import streamlit as st
if "expenses" not in st.session_state:
    st.session_state.expenses = []
def calculate_total(expenses):
    total = 0
    for e in expenses:
        total = total + e["amount"]
    return total

def calculate_category_total(expenses, category):
    total = 0
    for e in expenses:
        if e["category"] == category:
            total = total + e["amount"]
    return total

st.title("Spendly")
st.sidebar.title("Menu")
st.sidebar.write("Dashboard")
col1, col2, col3 = st.columns(3)


col2.metric("Monthly Budget", "₹0")
col3.metric("Remaining Balance", "₹0")
st.subheader("Add Expense")

amount = st.number_input("Amount", min_value=0.0)
category = st.selectbox("Category", ["Food", "Travel", "Shopping", "Bills", "Other"])
description = st.text_input("Description")
date = st.date_input("Date")

if st.button("Add Expense"):
    if description == "" or amount <= 0:
        st.error("Enter a description and an amount above 0.")
    else:
        expense = {
            "description": description,
            "amount": amount,
            "category": category,
            "date": str(date),
        }
        st.session_state.expenses.append(expense)
        
st.subheader("Expenses")
st.table(st.session_state.expenses)

total = calculate_total(st.session_state.expenses)
st.write("Total:", total)

col1.metric("Total Expenses", "₹" + str(calculate_total(st.session_state.expenses)))

for cat in ["Food", "Travel", "Shopping", "Bills", "Other"]:
    cat_total = calculate_category_total(st.session_state.expenses, cat)
    st.write(cat + ":", cat_total)
    
st.subheader("Delete Expense")
delete_index = st.number_input("Expense number to delete", min_value=0, step=1)

if st.button("Delete"):
    if 0 <= delete_index < len(st.session_state.expenses):
        st.session_state.expenses.pop(delete_index)
        st.rerun()
    else:
        st.error("No expense with that number.")

st.subheader("Edit Expense")
edit_index = st.number_input("Expense number to edit", min_value=0, step=1)

if 0 <= edit_index < len(st.session_state.expenses):
    selected = st.session_state.expenses[edit_index]
    st.write("Editing:", selected["description"])
    new_amount = st.number_input("New amount", min_value=0.0, value=selected["amount"])
    new_category = st.selectbox("New category", ["Food", "Travel", "Shopping", "Bills", "Other"], index=["Food", "Travel", "Shopping", "Bills", "Other"].index(selected["category"]))
    new_description = st.text_input("New description", value=selected["description"])
    if st.button("Save Changes"):
        selected["amount"] = new_amount
        selected["description"] = new_description
        selected["category"] = new_category
        st.rerun()
else:
    st.error("No expense with that number.")