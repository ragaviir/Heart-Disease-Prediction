def get_recommendation(age, bp, chol, sugar, risk):

    recommendations = []

    # ------------------------
    # Risk-Based Advice
    # ------------------------

    if risk == "High Risk":

        recommendations.extend([
            "Consult a cardiologist as soon as possible.",
            "Monitor your blood pressure regularly.",
            "Avoid smoking and alcohol.",
            "Follow your prescribed medications.",
            "Reduce stress through meditation or relaxation techniques."
        ])

    else:

        recommendations.extend([
            "Continue maintaining a healthy lifestyle.",
            "Exercise at least 30 minutes daily.",
            "Get regular annual health checkups."
        ])

    # ------------------------
    # Blood Pressure
    # ------------------------

    if bp >= 140:

        recommendations.append(
            "Reduce salt intake to help control blood pressure."
        )

    elif bp < 90:

        recommendations.append(
            "Drink enough water and consult your doctor if low blood pressure persists."
        )

    # ------------------------
    # Cholesterol
    # ------------------------

    if chol >= 240:

        recommendations.append(
            "Reduce fried foods, fast food, and saturated fats."
        )

    elif chol >= 200:

        recommendations.append(
            "Choose more whole grains, fruits, and vegetables."
        )

    # ------------------------
    # Blood Sugar
    # ------------------------

    if sugar == "Yes":

        recommendations.append(
            "Limit sugary foods and monitor blood sugar regularly."
        )

    # ------------------------
    # Age
    # ------------------------

    if age >= 60:

        recommendations.append(
            "Schedule regular heart health checkups due to age-related risk."
        )

    elif age < 30:

        recommendations.append(
            "Maintain an active lifestyle to support long-term heart health."
        )

    # ------------------------
    # General Advice
    # ------------------------

    recommendations.extend([
        "Drink 2–3 litres of water daily.",
        "Sleep 7–8 hours each night.",
        "Eat more fruits and vegetables.",
        "Maintain a healthy body weight."
    ])

    return recommendations