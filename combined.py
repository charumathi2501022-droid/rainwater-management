import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Rainwater Management System",
    layout="wide"
)

# ---------------- SIDEBAR NAVIGATION ----------------
st.sidebar.title("🌎 Rainwater Management System")

menu = st.sidebar.radio(
    "Select Module",
    [
        "🏠 Home",
        "🌧 Rainwater Harvesting Estimator",
        "🧮 Rain Water Calculator",
        "💧 Water Usage Tracker"
    ]
)

# ---------------- HOME ----------------
if menu == "🏠 Home":
    st.title("AI-Driven Rainwater Harvesting & Water Management System")
    st.write("""
    Welcome to the Integrated Rainwater Management Website.

    Features:
    - Rainwater harvesting estimation
    - Rainwater collection calculator
    - AI-based tank size suggestion
    - Daily water usage tracking
    - Tomorrow water usage prediction
    """)

# ---------------- RAINWATER HARVESTING ESTIMATOR ----------------
elif menu == "🌧 Rainwater Harvesting Estimator":

    st.title("🌧 Rainwater Harvesting Estimator")

    roof_area = st.number_input(
        "Enter Roof Area (square meters)",
        min_value=0.0
    )

    rainfall = st.number_input(
        "Enter Annual Rainfall (mm)",
        min_value=0.0
    )

    if st.button("Estimate Harvested Water"):
        harvested_water = roof_area * rainfall * 0.8
        st.success(
            f"Estimated Harvested Water: {harvested_water:.2f} liters"
        )

# ---------------- RAIN WATER CALCULATOR ----------------
elif menu == "🧮 Rain Water Calculator":

    st.title("🧮 Rain Water Calculator")

    rainfall_calc = st.number_input(
        "Enter Rainfall (mm)",
        min_value=0.0,
        key="rain_calc"
    )

    area_calc = st.number_input(
        "Enter Roof Area (m²)",
        min_value=0.0,
        key="area_calc"
    )

    efficiency = st.slider(
        "Collection Efficiency",
        min_value=0.0,
        max_value=1.0,
        value=0.8
    )

    # AI Suggestion Function
    def ai_suggestion(water_amount):
        if water_amount < 500:
            return "Use a small tank (500L)"
        elif water_amount < 2000:
            return "Use a medium tank (1000–2000L)"
        else:
            return "Use a large tank (2000L+)"

    if st.button("Calculate Water Collection"):
        collected_water = rainfall_calc * area_calc * efficiency

        st.success(
            f"Collected Water: {collected_water:.2f} liters"
        )

        suggestion = ai_suggestion(collected_water)

        st.info(f"AI Suggestion: {suggestion}")

# ---------------- WATER USAGE TRACKER ----------------
elif menu == "💧 Water Usage Tracker":

    st.title("💧 Water Usage Tracker")

    name = st.text_input("Enter your name")

    today_usage = st.number_input(
        "Enter water used today (litres)",
        min_value=0
    )

    if st.button("Submit Usage"):
        st.success(
            f"{name}, you used {today_usage} litres of water today!"
        )

    if st.button("Predict Tomorrow Usage"):

        # Simple AI Prediction Logic
        if today_usage > 150:
            prediction = today_usage + 20
        elif today_usage > 80:
            prediction = today_usage + 10
        else:
            prediction = today_usage + 5

        st.info(
            f"Predicted usage for tomorrow: {prediction} litres"
        )

        if prediction > 150:
            st.warning("⚠️ High usage expected! Try saving water.")
        else:
            st.success("✅ Good water management predicted!")
