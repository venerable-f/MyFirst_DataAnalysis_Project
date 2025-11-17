import streamlit as st 

# ==========================================================
# 1. DEFINE CONSTANTS IN GLOBAL SCOPE (FIXES NameError)
# These are now visible to the entire script.
# ==========================================================
NORMAL_MIN = 12.0
NORMAL_MAX = 15.5

# 2. Main Analysis Function (Clinical Logic)
def analyze_result(value):
    """
    Classifies the Hemoglobin (HGB) value as High, Normal, or Low.
    """
    # 3. Conditional Logic for Result Classification (Uses constants defined above)
    if value < NORMAL_MIN:
        # If value is below the minimum threshold
        return "Low", "red"
    elif value > NORMAL_MAX:
        # If value is above the maximum threshold
        return "High", "orange"
    else:
        # If value is within the normal range
        return "Normal", "green"

# ==========================================================
# 4. Building the Web Interface (Frontend) using Streamlit
# ==========================================================

# Set the title of the application
st.title("🔬 Preliminary Laboratory Result Analyzer (HGB Index)")
st.write("Use the slider to select a Hemoglobin value, and the app will classify it immediately.")

# 5. User Input: Slider
hgb_value = st.slider(
    "Enter Hemoglobin (HGB) value in g/dL:", 
    min_value=8.0, 
    max_value=20.0, 
    value=14.0, 
    step=0.1
)

# Display the user's input
st.subheader(f"Input Value: {hgb_value} g/dL")

# 6. Execute Analysis and Display Result
# Call the analysis function to get the status and color
status, color = analyze_result(hgb_value)

# Display the final result with custom color formatting
st.markdown(f"## Result Status:")
st.markdown(f"<h1 style='color:{color};'>{status}</h1>", unsafe_allow_html=True)

# 7. Explanation of Standards Used
# This line now successfully accesses the constants defined in the global scope.
st.info(f"Criteria Used (Adults): Normal range is between {NORMAL_MIN} and {NORMAL_MAX} g/dL.")
