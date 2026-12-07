import streamlit as st
if "customer" not in st.session_state:
  st.session_state.customers = []


st.title("Installment Management System")
st.write("Welcome to the Customer and Payments Management System")
st.button("Add Customer")
st.subheader("Add New Customer")


name = st.text_input("Customer Name")
phone = st.text_input("Phone Number")


if st.button("Save Customer"):
  if name and phone:
    st.session_state.customers.append({  "name": name, "phone": phone })
    st.success("customer added succesfully!!")
  else:
    st.warning("please enter customer name and number")
    
st. subheader("Customers List")
st. write("st.session_state.customers")
    
