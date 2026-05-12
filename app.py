import pandas as pd
import numpy as np
import pickle as pkl
import streamlit as st

model = pkl.load(open('MIPML.pkl','rb'))

st.markdown(
    """
    <h1 style="font-size:50px; text-align:center,color=#C0C0C0">Medical Insurance Premium Prediction</h1>
    <p style="font-size:20px; color:gray;">Please enter correct information to predict insurance premium</p>
    """,
    unsafe_allow_html=True
)

gender = st.selectbox('Choose Your Gender',['Male','Female'])
smoker = st.selectbox('Are you a Smoker?',['Yes','No'])
region = st.selectbox('Choose Your Region',['SouthEast','SouthWest','NorthEast','NorthWest'])
age = st.slider('Enter Your Age',18,100)
bmi = st.slider('Enter Your BMI',10,150)
children = st.slider('Choose No. of Children',0,5)


if gender == 'Female':
    gender = 0
else:
    gender = 1
if smoker == 'No':
    smoker = 0
else:
    smoker = 1
if region == 'SouthEast':
    region = 0
if region == 'SouthWest':
    region = 1
if region == 'NorthEast':
    region = 2
else:
    region = 3


input_data = (age,gender,bmi,children,smoker,region)
input_data = np.asarray(input_data)
input_data = input_data.reshape(1,-1)
if st.button('predict'):
    try:
        predicted_premium = model.predict(input_data)

        display_string = 'Your Insurance Premium will be '+ str(round(predicted_premium[0],2)) + 'Rs.'

        st.markdown(display_string)
    except Exception as e:
        st.error(f"incorect information{e}")

