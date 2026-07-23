Student Grade App
Gen AI Architect Program - Assignment 3 (Streamlit)
 
Turns a mark (0-100) into a letter grade using this scale:
    90 - 100  -> A
    80 - 89   -> B
    70 - 79   -> C
    60 - 69   -> D
    below 60  -> E
Boundaries are inclusive: exactly 90 is an A, exactly 80 is a B, and so on.
 
Run it:
    pip install streamlit
    streamlit run grade_app.py
"""
 
import streamlit as st
 
 
def get_grade(mark):
    """Pure-Python grading logic. Returns the letter grade for a valid mark."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"
 
 
# --------------------------------------------------------------------------- #
# User interface
# --------------------------------------------------------------------------- #
st.set_page_config(page_title="Student Grade App", page_icon="🎓")
st.title("🎓 Student Grade App")
st.write("Enter a mark between 0 and 100 to see the matching grade.")
 
# number_input already restricts the range, so the value is always valid,
# but we still guard the edges to show a friendly message.
mark = st.number_input(
    "Enter your mark (0-100):",
    min_value=0.0,
    max_value=100.0,
    value=None,          # start empty so nothing shows until the user acts
    step=1.0,
    format="%.0f",
    help="Any number from 0 to 100. Values outside this range are not allowed.",
)
 
if mark is None:
    # Field left empty.
    st.info("Please enter a mark to see the grade.")
elif mark < 0 or mark > 100:
    # Extra safety net in case the widget limits are bypassed.
    st.error("That is not a valid mark. Please enter a number between 0 and 100.")
else:
    grade = get_grade(mark)
    st.success(f"Mark: {int(mark)}  ->  Grade: {grade}")
 
    # A little extra clarity with a metric display.
    col1, col2 = st.columns(2)
    col1.metric("Mark", int(mark))
    col2.metric("Grade", grade)
 
st.caption("Grading scale: 90-100 A · 80-89 B · 70-79 C · 60-69 D · below 60 E")
 
