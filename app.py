import streamlit as st

SUBJECTS = ["Maths", "Science", "English"]
PASS_MARK = 40


def get_grade(average):
    if average >= 75:
        return "A"
    if average >= 65:
        return "B"
    if average >= 55:
        return "C"
    if average >= PASS_MARK:
        return "S"
    return "F"


def analyze(name, marks):
    total = sum(marks.values())
    average = total / len(marks)
    passed = all(mark >= PASS_MARK for mark in marks.values())
    return {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": get_grade(average) if passed else "F",
        "status": "PASS" if passed else "FAIL",
    }


st.set_page_config(page_title="Student Grade Analyzer", page_icon="📚", layout="wide")
st.title("📚 Student Grade Analyzer")
st.caption("Enter student marks to calculate grades and review class performance.")

if "students" not in st.session_state:
    st.session_state.students = []

with st.form("student_form", clear_on_submit=True):
    st.subheader("Add a student")
    name = st.text_input("Student name")
    columns = st.columns(len(SUBJECTS))
    marks = {
        subject: columns[index].number_input(
            f"{subject} marks", min_value=0.0, max_value=100.0, value=0.0, step=1.0
        )
        for index, subject in enumerate(SUBJECTS)
    }
    submitted = st.form_submit_button("Add student", type="primary")

if submitted:
    if not name.strip():
        st.error("Please enter a student name.")
    else:
        st.session_state.students.append(analyze(name.strip(), marks))
        st.success(f"Added {name.strip()}.")

students = st.session_state.students
if students:
    st.subheader("Student reports")
    for student in students:
        with st.expander(f"{student['name']} — {student['grade']} ({student['status']})", expanded=True):
            st.write(student["marks"])
            c1, c2, c3 = st.columns(3)
            c1.metric("Total", f"{student['total']:g} / {len(SUBJECTS) * 100}")
            c2.metric("Average", f"{student['average']:.2f}")
            c3.metric("Result", student["status"])

    st.subheader("Class summary")
    class_average = sum(student["average"] for student in students) / len(students)
    top_student = max(students, key=lambda student: student["average"])
    pass_count = sum(student["status"] == "PASS" for student in students)
    c1, c2, c3 = st.columns(3)
    c1.metric("Class average", f"{class_average:.2f}")
    c2.metric("Top student", top_student["name"], f"{top_student['average']:.2f} average")
    c3.metric("Passed", f"{pass_count}/{len(students)}")

    if st.button("Clear all students"):
        st.session_state.students = []
        st.rerun()
else:
    st.info("No students yet. Add one using the form above.")
