import streamlit as st


def calculate(num1: float, op: str, num2: float):
    if op == "+":
        return num1 + num2, None
    elif op == "-":
        return num1 - num2, None
    elif op == "*":
        return num1 * num2, None
    elif op == "/":
        if num2 == 0:
            return None, "Error: Cannot divide by zero."
        return num1 / num2, None
    return None, "Error: Invalid operator."


st.set_page_config(page_title="Smart Calculator", page_icon="🧮")
st.title("🧮 Smart Calculator")
st.caption("Part of Python-25-Projects (`01_Smart_Calculator`)")
st.write("Enter two numbers and choose an operation.")

col1, col2 = st.columns(2)
with col1:
    num1 = st.number_input("First number", value=0.0, step=1.0)
with col2:
    num2 = st.number_input("Second number", value=0.0, step=1.0)

op = st.selectbox("Operator", ["+", "-", "*", "/"])

if st.button("Calculate", use_container_width=True):
    result, error = calculate(num1, op, num2)
    if error:
        st.error(error)
    else:
        st.success(f"Result: {result}")
