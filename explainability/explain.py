import streamlit as st
import shap
import joblib
from matplotlib import pyplot as plt
import pandas as pd

model = joblib.load("models/heart_model.pkl")


def explain_prediction(input_data):

    st.subheader("🧠 AI Prediction Explanation")

    explainer = shap.TreeExplainer(model)

    shap_values = explainer.shap_values(input_data)

    fig = plt.figure()

    shap.summary_plot(

        shap_values,

        input_data,

        show=False

    )

    st.pyplot(fig)