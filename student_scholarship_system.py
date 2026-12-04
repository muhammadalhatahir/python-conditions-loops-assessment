"""
Student Scholarship Eligibility System
Checks scholarship eligibility using marks, attendance, and family income.
"""

def get_non_empty_name(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: name cannot be empty. Please try again.")


def get_percentage(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("Error: enter a percentage between 0 and 100.")
        except ValueError:
            print("Error: please enter a valid number.")


def get_income(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Error: income cannot be negative.")
        except ValueError:
            print("Error: please enter a valid number.")


def main():
    print("=" * 50)
    print("       STUDENT SCHOLARSHIP ELIGIBILITY SYSTEM")
    print("=" * 50)

    student_name = get_non_empty_name("Enter student name: ")
    marks = get_percentage("Enter marks percentage: ")
    attendance = get_percentage("Enter attendance percentage: ")
    monthly_income = get_income("Enter monthly family income (Rs.): ")

    # Collect every reason so the report can show all unmet conditions.
    reasons = []
    if marks < 80:
        reasons.append("Marks are below the required 80%.")
    if attendance < 85:
        reasons.append("Attendance is below the required 85%.")
    if monthly_income > 50000:
        reasons.append("Monthly family income is above Rs. 50,000.")

    print("\n" + "=" * 50)
    print("             SCHOLARSHIP EVALUATION REPORT")
    print("=" * 50)
    print(f"Student Name           : {student_name}")
    print(f"Marks                  : {marks:.2f}%")
    print(f"Attendance             : {attendance:.2f}%")
    print(f"Monthly Family Income  : Rs. {monthly_income:,.2f}")

    if not reasons:
        if marks >= 90:
            scholarship_type = "Full Scholarship"
        else:
            scholarship_type = "Partial Scholarship"
        print("Eligibility Status     : ELIGIBLE")
        print(f"Scholarship Award      : {scholarship_type}")
    else:
        print("Eligibility Status     : NOT ELIGIBLE")
        print("Scholarship Award      : None")
        print("Reason(s):")
        for reason in reasons:
            print(f"- {reason}")

    print("=" * 50)


if __name__ == "__main__":
    main()
