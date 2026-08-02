import streamlit as st

def chatbot_page():

    st.title("🤖 HeartCare AI Assistant")

    st.write(
        "Ask general questions about heart health, lifestyle, and your prediction."
    )

    question = st.text_input(
        "Ask your question"
    )

    if st.button("Get Answer"):

        q = question.lower()

        if "high risk" in q:

            answer = """
A High Risk prediction means your entered health information is similar to patterns seen in people with heart disease.

This does not confirm that you have heart disease.

Please consult a qualified healthcare professional for proper diagnosis.
"""

        elif "low risk" in q:

            answer = """
Low Risk means your information suggests a lower likelihood of heart disease.

Continue maintaining a healthy lifestyle and attend regular health checkups.
"""

        elif "cholesterol" in q:

            answer = """
To reduce cholesterol:

• Eat more fruits and vegetables

• Avoid fried foods

• Eat whole grains

• Exercise regularly

• Avoid smoking
"""

        elif "blood pressure" in q:

            answer = """
Healthy habits for blood pressure:

• Reduce salt intake

• Exercise daily

• Maintain healthy weight

• Reduce stress

• Take prescribed medicines if advised
"""

        elif "exercise" in q:

            answer = """
Recommended exercise:

• Walking

• Cycling

• Swimming

• Yoga

Aim for at least 30 minutes most days of the week.
"""

        elif "diet" in q:

            answer = """
Heart Healthy Diet

• Fruits

• Vegetables

• Oats

• Brown rice

• Fish

Avoid sugary drinks and processed foods.
"""

        else:

            answer = """
I'm sorry, I couldn't understand that question.

Try asking about:

• Heart Disease

• Cholesterol

• Blood Pressure

• Exercise

• Diet

• High Risk

• Low Risk
"""

        st.info(answer)

    st.divider()

    st.caption(
        "⚠ This assistant provides general educational information and is not a substitute for professional medical advice."
    )