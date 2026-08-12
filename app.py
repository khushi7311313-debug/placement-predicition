import streamlit as st
import pickle
model = pickle.load(open('model.pkl','rb'))
st.title("placement prediction")
cgpa = st.number_input("enter cgpa")
iq = st.number_input("enter iq")
if st.button("predict placement"):
    prediction=model.predict([[cgpa,iq]])
    if prediction[0]==1:
        st.success("placed")
    else:
        st.error("not placed")
