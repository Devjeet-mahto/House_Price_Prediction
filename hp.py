import streamlit as st
import pickle
import warnings
warnings.filterwarnings("ignore")
st.header("House Price Prediction")
ss = st.number_input("Enter the Size_sqft")
b = st.number_input("Enter number of Bedrooms")
Age = st.number_input("Enter Age")
Distance = st.number_input("Enter Distance_to_City ")
btn = st.button("predict!")
if btn:
   

    model = pickle.load(open("hpp.pkl", "rb"))
    res = model.predict([[ss,b,Age,Distance]])[0]
    st.markdown(f"Predicted Price : {res}")