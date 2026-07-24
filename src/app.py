import streamlit as st
import joblib
import pandas as pd




st.set_page_config(
    page_title="Customer Purchase Prediction",
    page_icon="🌳",
    layout="centered"
)
model=joblib.load("models/decision_tree_model.pkl")

st.title("🌳 Customer Purchase Prediction")
st.markdown("Predict whether a customer will purchase a product.")
st.write("Enter costomer details below")
st.sidebar.title("About")

st.sidebar.info(
    """
    **Machine Learning Project**

    Algorithm: Decision Tree Classifier

    Developed by: Durga Prasad
    """
)

age=st.number_input("Enter Age",min_value=18,max_value=100,value=30)
salary=st.number_input("Enter salary",min_value=10000,max_value=200000,value=50000)

if st.button("predict"):
    new_customer=pd.DataFrame({
        "Age":[age],
        "Salary":[salary]
    })
    prediction=model.predict(new_customer)
    if prediction[0] == 1:
        st.success("✅ Customer Will Purchase")
    else:
        st.error("❌ Customer Will NOT Purchase")
st.write("---")
st.caption("Developed using Python, Scikit-learn and Streamlit")
#