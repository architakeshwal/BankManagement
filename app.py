import streamlit as st
import json
from pathlib import Path
import random
import string

class Bank:
    database = "database.json"
    data = []

    # Load database
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            data = []
    except Exception as err:
        st.error(f"Error reading database: {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(cls.data))

    @staticmethod
    def __accountno():
        alpha = random.choices(string.ascii_letters, k=5)
        digits = random.choices(string.digits, k=4)
        acc = alpha + digits
        random.shuffle(acc)
        return "".join(acc)

    def create_account(self, name, email, phone, pin):
        if len(str(pin)) != 4:
            return "PIN must be 4 digits."

        if len(str(phone)) != 10:
            return "Phone number must be 10 digits."

        d = {
            "Name": name,
            "Email": email,
            "phone no": int(phone),
            "pin": int(pin),
            "account no": Bank.__accountno(),
            "balance": 0
        }

        Bank.data.append(d)
        Bank.__update()
        return f"Account created successfully! Your Account Number: {d['account no']}"

    def deposit(self, acc, pin, amount):
        user = [i for i in Bank.data if i["account no"] == acc and i["pin"] == pin]
        if not user:
            return "Invalid account or PIN."

        if amount <= 0:
            return "Invalid amount."

        user[0]["balance"] += amount
        Bank.__update()
        return "Deposit successful!"

    def withdraw(self, acc, pin, amount):
        user = [i for i in Bank.data if i["account no"] == acc and i["pin"] == pin]
        if not user:
            return "Invalid account or PIN."

        if user[0]["balance"] < amount:
            return "Insufficient balance."

        user[0]["balance"] -= amount
        Bank.__update()
        return "Withdrawal successful!"

    def details(self, acc, pin):
        user = [i for i in Bank.data if i["account no"] == acc and i["pin"] == pin]
        if not user:
            return None
        return user[0]

    def delete_account(self, acc, pin):
        user = [i for i in Bank.data if i["account no"] == acc and i["pin"] == pin]
        if not user:
            return "Account not found."

        Bank.data.remove(user[0])
        Bank.__update()
        return "Account deleted successfully."


bank = Bank()

# ---------------- STREAMLIT UI ---------------- #

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Select Action",
    ["Create Account", "Deposit Money", "Withdraw Money", "View Details", "Update Details", "Delete Account"]
)

# Create Account
if menu == "Create Account":
    st.header("Create New Account")
    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone (10 digits)")
    pin = st.text_input("4-Digit PIN", type="password")

    if st.button("Create Account"):
        msg = bank.create_account(name, email, phone, pin)
        st.success(msg)

# Deposit
elif menu == "Deposit Money":
    st.header("Deposit Money")
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)
    amount = st.number_input("Amount", step=1)

    if st.button("Deposit"):
        st.success(bank.deposit(acc, pin, amount))

# Withdraw
elif menu == "Withdraw Money":
    st.header("Withdraw Money")
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)
    amount = st.number_input("Amount", step=1)

    if st.button("Withdraw"):
        st.success(bank.withdraw(acc, pin, amount))

# View Details
elif menu == "View Details":
    st.header("Account Details")
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)

    if st.button("Show Details"):
        user = bank.details(acc, pin)
        if user:
            st.json(user)
        else:
            st.error("Invalid account or PIN.")

# Update Details
elif menu == "Update Details":
    st.header("Update Account Details")
    st.info("⚠ Updating details is not implemented in UI yet. Ask if you want it added.")

# Delete Account
elif menu == "Delete Account":
    st.header("Delete Account")
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)

    if st.button("Delete"):
        st.warning(bank.delete_account(acc, pin))