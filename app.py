import streamlit as st

st.set_page_config(
    page_title="Smart Student Planner",
    page_icon="📚",
    layout="centered",
)

st.title("📚 Smart Student Planner")
st.write("Plan your study time and see how many hours you can dedicate to each subject.")

st.subheader("Your study plan")

number_of_subjects = st.slider(
    "Number of subjects",
    min_value=1,
    max_value=12,
    value=5,
    help="Choose how many subjects you need to prepare for.",
)

daily_study_hours = st.slider(
    "Daily study hours",
    min_value=1.0,
    max_value=16.0,
    value=4.0,
    step=0.5,
    help="How many hours can you study each day?",
)

days_until_exam = st.slider(
    "Days until exams",
    min_value=1,
    max_value=180,
    value=30,
    help="How many days do you have before your exams begin?",
)

total_hours = daily_study_hours * days_until_exam
hours_per_subject = total_hours / number_of_subjects
daily_hours_per_subject = daily_study_hours / number_of_subjects

st.divider()
st.subheader("Your study time")

col1, col2 = st.columns(2)
col1.metric("Total available study hours", f"{total_hours:,.1f} hrs")
col2.metric("Hours per subject", f"{hours_per_subject:,.1f} hrs")

st.caption(
    f"If you divide your time equally, aim for about "
    f"{daily_hours_per_subject:.1f} hours per subject each day."
)

st.subheader("Suggested time allocation")
for subject_number in range(1, number_of_subjects + 1):
    st.write(f"**Subject {subject_number}**")
    st.progress(1.0 / number_of_subjects)
    st.write(f"{hours_per_subject:.1f} total hours")

st.info(
    "This is an equal-time estimate. You can adjust the allocation based on "
    "each subject's difficulty, your confidence, and the exam timetable."
)
