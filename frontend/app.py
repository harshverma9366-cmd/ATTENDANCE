import streamlit as st
import sys
import os

# Connect frontend with backend folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(BASE_DIR, "backend")
sys.path.append(BACKEND_DIR)

from logic import calculate_attendance

st.set_page_config(page_title="Attendance Tracker", page_icon="📊")

st.title("Attendance Tracker 📊")

col1, col2 = st.columns(2)

attended = col1.number_input("Classes Attended", min_value=0, value=15)
total = col2.number_input("Total Classes", min_value=1, value=20)

if attended > total:
    st.error("Classes attended cannot be greater than total classes.")
else:
    data = calculate_attendance(attended, total)

    st.metric("Current Percentage", f"{data['percentage']}%")

    if data["status"] == "Red":
        st.error(f"Status: Critical! Need {data['needed']} more consecutive classes.")
    elif data["status"] == "Yellow":
        st.warning(f"Status: At Risk. Need {data['needed']} more classes to stabilize.")
    else:
        st.success("Status: Safe! Keep it up.")

    st.write("---")
    st.subheader("How your data flows")

    st.write("""
    1. You enter attended and total classes.
    2. Streamlit sends values to `logic.py`.
    3. `calculate_attendance()` calculates percentage and status.
    4. Result is shown on this page.
    """)

    st.progress(min(data["percentage"] / 100, 1.0))