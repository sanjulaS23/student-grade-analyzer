"""Student Grade Analyzer - enter marks, then view a performance report."""

SUBJECTS = ["Maths", "Science", "English"]
PASS_MARK = 40


def read_mark(subject):
    """Keep asking until the user enters a number from 0 to 100."""
    while True:
        try:
            mark = float(input(f"  {subject} marks (0-100): "))
        except ValueError:
            print("  Please enter a number.")
            continue
        if 0 <= mark <= 100:
            return mark
        print("  Marks must be between 0 and 100.")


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
    """marks is a dictionary: {subject: mark}."""
    total = sum(marks.values())
    average = total / len(marks)
    # A student must pass every subject
    passed = all(m >= PASS_MARK for m in marks.values())
    return {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": get_grade(average) if passed else "F",
        "status": "PASS" if passed else "FAIL",
    }


def add_student(students):
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    marks = {}
    for subject in SUBJECTS:
        marks[subject] = read_mark(subject)
    students.append(analyze(name, marks))
    print(f"{name} added.")


def show_report(students):
    if not students:
        print("No students yet.")
        return
    print("\n===== PERFORMANCE REPORT =====")
    for s in students:
        print(f"\nName   : {s['name']}")
        for subject, mark in s["marks"].items():
            print(f"  {subject:<8}: {mark:g}")
        print(f"Total  : {s['total']:g}")
        print(f"Average: {s['average']:.2f}")
        print(f"Grade  : {s['grade']}  ({s['status']})")

    top = max(students, key=lambda s: s["average"])
    class_average = sum(s["average"] for s in students) / len(students)
    pass_count = sum(1 for s in students if s["status"] == "PASS")
    print("\n----- Class Summary -----")
    print(f"Class average: {class_average:.2f}")
    print(f"Top student  : {top['name']} ({top['average']:.2f})")
    print(f"Passed       : {pass_count}/{len(students)}")


def main():
    students = []
    while True:
        print("\n1. Add student\n2. Show report\n3. Exit")
        choice = input("Choose (1-3): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_report(students)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
