import streamlit as st


if "customers" not in st.session_state:
    st.session_state.customers = []

if "page" not in st.session_state:
    st.session_state.page = "home"



if st.session_state.page == "home":

    st.title("Installment Management System")

    st.write("Welcome to the Customer and Payments Management System")

    if st.button("Add Customer"):
        st.session_state.page = "add"
        st.rerun()

    if st.button("Customer List"):
        st.session_state.page = "list"
        st.rerun()



elif st.session_state.page == "add":

    st.title("Add New Customer")

    name = st.text_input("Customer Name")
    phone = st.text_input("Phone Number")

    if st.button("Save Customer"):
        if name and phone:
            st.session_state.customers.append({
                "name": name,
                "phone": phone
            })
            st.success("Customer added successfully!")
        else:
            st.warning("Please enter customer name and phone number")

    if st.button("Back to Home"):
        st.session_state.page = "home"
        st.rerun()



elif st.session_state.page == "list":

    st.title("Customers List")

    if st.session_state.customers:
        for customer in st.session_state.customers:
            st.write("Customer Name:", customer["name"])
            st.write("Phone Number:", customer["phone"])
            st.divider()
    else:
        st.info("No customers added yet.")

    if st.button("Back to Home"):
        st.session_state.page = "home"
        st.rerun()
