import streamlit as st

weight = st.number_input("Enter your weight in kilogram")
height = st.number_input("Enter your height in m")

if st.button('Calculate'): 
    bmi = weight/(height**2)
    st.write(bmi)