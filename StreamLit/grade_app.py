from typing import Dict, List
import pandas as pd
import streamlit as st
from typing import Dict, List, Optional, Tuple
#from grade_stats.stats import calculate_average, find_highest, find_lowest

GRADE_COLORS: Dict[str, str] = {
    "A": "background-color: #d4edda; color: #155724; font-weight: bold;",
    "B": "background-color: #d1ecf1; color: #0c5460; font-weight: bold;",
    "C": "background-color: #fff3cd; color: #856404; font-weight: bold;",
    "D": "background-color: #ffe5d0; color: #8a3b08; font-weight: bold;",
    "E": "background-color: #f8d7da; color: #721c24; font-weight: bold;",
}

StudentRecord = Dict[str, object]


def calculate_average(students: List[StudentRecord]) -> Optional[float]:
    """Return the average mark across all students, or None if empty."""
    if not students:
        return None
    total = sum(float(s["mark"]) for s in students)
    return total / len(students)


def find_highest(students: List[StudentRecord]) -> Optional[Tuple[str, str, float]]:
    """Return (name, roll_no, mark) for the highest mark, or None if empty."""
    if not students:
        return None
    top_student = max(students, key=lambda s: float(s["mark"]))
    return (
        str(top_student["name"]),
        str(top_student["roll_no"]),
        float(top_student["mark"]),
    )


def find_lowest(students: List[StudentRecord]) -> Optional[Tuple[str, str, float]]:
    """Return (name, roll_no, mark) for the lowest mark, or None if empty."""
    if not students:
        return None
    low_student = min(students, key=lambda s: float(s["mark"]))
    return (
        str(low_student["name"]),
        str(low_student["roll_no"]),
        float(low_student["mark"]),
    )

def assign_grade(mark: float) -> str:
    """Return letter grade based on mark (0-100)."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def generate_roll_no(students: List[Dict[str, object]], prefix: str = "R") -> str:
    """Generate the next unique sequential roll number starting at R001."""
    max_num = 0
    for student in students:
        raw_roll = str(student.get("roll_no", "")).strip()
        if raw_roll.upper().startswith(prefix.upper()):
            suffix = raw_roll[len(prefix) :]
            if suffix.isdigit():
                max_num = max(max_num, int(suffix))
    return f"{prefix}{max_num + 1:03d}"


def format_mark(mark: float) -> str:
    """Format mark cleanly without unnecessary trailing zeros when whole."""
    return f"{int(mark)}" if mark.is_integer() else f"{mark:.2f}"


def build_table_rows(students: List[Dict[str, object]]) -> List[Dict[str, str]]:
    """Format student records into table rows using existing logic."""
    rows: List[Dict[str, str]] = []
    for student in students:
        roll_no = str(student["roll_no"])
        name = str(student["name"])
        mark = float(student["mark"])
        grade = assign_grade(mark)
        rows.append(
            {
                "Roll No": roll_no,
                "Name": name,
                "Mark": format_mark(mark),
                "Grade": grade,
            }
        )
    return rows


def style_grade_column(val: str) -> str:
    """Return CSS style string based on grade letter."""
    return GRADE_COLORS.get(str(val).strip().upper(), "")


def main() -> None:
    st.title("Student Grade Calculator")

    if "students" not in st.session_state:
        st.session_state.students = []

    students: List[Dict[str, object]] = st.session_state.students

    name = st.text_input("Enter student name").strip()
    mark = float(
        st.number_input(
            "Enter mark (0 - 100)",
            value=0.0,
            step=1.0,
        )
    )

    if st.button("Add Student"):
        if not name:
            st.error("Error: Student name cannot be empty. Please try again.")
        elif mark < 0 or mark > 100:
            st.error(
                "Error: Mark must be between 0 and 100 (inclusive). "
            )
        else:
            roll_no = generate_roll_no(students, prefix="R")
            students.append({"roll_no": roll_no, "name": name, "mark": mark})
            grade = assign_grade(mark)
            st.success(
                f"Added {name} [Roll: {roll_no}] with mark {format_mark(mark)} (Grade: {grade})."
            )

    st.subheader("Student Roster")
    if not students:
        st.info("No students added yet.")
    else:
        df = pd.DataFrame(build_table_rows(students))
        styled_df = df.style.map(style_grade_column, subset=["Grade"])
        st.dataframe(styled_df, use_container_width=True, hide_index=True)
        st.caption(f"Total Students: {len(students)}")

        st.subheader("Class Summary")
        avg = calculate_average(students)
        highest = find_highest(students)
        lowest = find_lowest(students)

        if avg is not None:
            st.write(f"**Class Average:** {avg:.2f}")
        if highest is not None:
            high_name, high_roll, high_mark = highest
            st.write(
                f"**Highest Mark:** {format_mark(high_mark)} ({high_name}, Roll: {high_roll})"
            )
        if lowest is not None:
            low_name, low_roll, low_mark = lowest
            st.write(
                f"**Lowest Mark:** {format_mark(low_mark)} ({low_name}, Roll: {low_roll})"
            )


if __name__ == "__main__":
    main()