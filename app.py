import streamlit as st
customer = []
st.title("Installment Management System")
st.write("Welcome to the Customer and Payments Management System")
st.button("Add Customer")
st.subheader("Add New Customer")
st.write(customer)
name = st.text_input("Customer Name")
phone = st.text_input("Phone Number")
if st.button("Save Customer"):
  if name and phone:
    customer.append({  "name": name, "phone": phone })
    st.success("customer added succesfully!!")
  else:
    st.warning("please enter customer name and number")
