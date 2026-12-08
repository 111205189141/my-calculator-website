import streamlit as st
# website title
st.title("My calculator")
# welcome message
st.write("Welcome to my first Python website!")
# get the numbers from users
num1 = st.number_input("Enter your first number")
num2 = st.number_input("Enter your second number")
# let the user choose an operation
operation = st.selectbox("Choose an operation", ["+", "-", "*", "/"])
#calculate button
if st.button("Calculate"):
    result = None
    
    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "*":
        result = num1 * num2

    elif operation == "/":
        if num2 == 0:
            st.error("You cannot divide by zero!")
        else:
            result = num1 / num2

    if result is not None:
        st.success(f"The result is: {result}")
    