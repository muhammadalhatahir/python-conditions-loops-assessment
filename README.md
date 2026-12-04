# Python Conditions and Loops Assessment

## 1. Project Title and Overview

**Project Name:** Python Conditions and Loops Assessment

This project contains two separate command-line Python applications created to practise conditional statements, loops, input validation, calculations, counters, and accumulators.

The project includes:
- `student_scholarship_system.py`
- `pharmacy_inventory_system.py`

Both programs validate user input and display clear reports.

## 2. Description of Both Programs

### Program 1: Student Scholarship Eligibility System

This program checks whether a student qualifies for a university scholarship using marks, attendance, and monthly family income.

**Information requested:** student name, marks percentage, attendance percentage, and monthly family income in Pakistani Rupees (Rs.).

**Eligibility rules:**
- Marks must be at least 80%.
- Attendance must be at least 85%.
- Monthly family income must be Rs. 50,000 or less.

**Scholarship categories:**
- **Full Scholarship:** eligible student with marks of 90% or above.
- **Partial Scholarship:** eligible student with marks from 80% to below 90%.
- **Not Eligible:** if one or more eligibility requirements are not met. The program displays every reason.

**Input validation:** name cannot be empty; marks and attendance must be between 0 and 100; income cannot be negative; invalid numeric input is rejected.

### Program 2: Smart Pharmacy Inventory and Sales System

This program processes medicine sales and calculates the pharmacy's total daily revenue.

For each medicine, it requests the medicine name, available stock, price per unit, and quantity sold.

**Program operations:**
- Checks that quantity sold does not exceed available stock.
- Calculates sale amount: `quantity sold × price per unit`.
- Calculates remaining stock: `available stock − quantity sold`.
- Displays a low-stock warning when remaining stock is below 10 units.
- Adds each sale amount to total revenue.
- Counts medicines that need restocking.
- Displays a final daily sales report.

## 3. Python Concepts Used

- Variables and meaningful variable names
- `input()` and `print()`
- Strings, integers, and floating-point numbers
- Type conversion using `int()` and `float()`
- Conditional statements: `if`, `elif`, and `else`
- `for` loops and `range()`
- `while` loops for input validation
- Conditions inside loops
- Arithmetic operators: addition (`+`), subtraction (`-`), and multiplication (`*`)
- Counters and accumulators
- Functions
- Exception handling using `try` and `except`
- Comments and proper code indentation

## 4. How to Run Both Programs

### Requirements

- Python 3.8 or newer
- No third-party packages are required.

### Project Structure

```text
python-conditions-loops-assessment/
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

Open a terminal in the project directory.

**Run the scholarship program:**

```bash
python student_scholarship_system.py
```

**Run the pharmacy program:**

```bash
python pharmacy_inventory_system.py
```

If your system uses `python3`, replace `python` with `python3`.

## 5. Sample Input and Output

### A. Student Scholarship Eligibility System

**Sample input:**

```text
Enter student name: Ayesha Khan
Enter marks percentage: 92
Enter attendance percentage: 90
Enter monthly family income (Rs.): 45000
```

**Sample output:**

```text
==================================================
             SCHOLARSHIP EVALUATION REPORT
==================================================
Student Name           : Ayesha Khan
Marks                  : 92.00%
Attendance             : 90.00%
Monthly Family Income  : Rs. 45,000.00
Eligibility Status     : ELIGIBLE
Scholarship Award      : Full Scholarship
==================================================
```

### B. Smart Pharmacy Inventory and Sales System

**Sample input:**

```text
How many medicines will be processed? 2

--- Medicine 1 of 2 ---
Medicine name: Paracetamol
Available stock (units): 30
Price per unit (Rs.): 20
Quantity sold (units): 8

--- Medicine 2 of 2 ---
Medicine name: Cough Syrup
Available stock (units): 12
Price per unit (Rs.): 150
Quantity sold (units): 5
```

**Sample output:**

```text
Sale amount       : Rs. 160.00
Remaining stock   : 22 unit(s)
Stock status      : Sufficient

Sale amount       : Rs. 750.00
Remaining stock   : 7 unit(s)
LOW-STOCK WARNING: Cough Syrup needs restocking.

=======================================================
                  DAILY SALES REPORT
=======================================================
Medicines processed       : 2
Total revenue             : Rs. 910.00
Medicines needing restock : 1
=======================================================
```

## 6. Unit Cases, Test Cases, and Test Results

The following test cases were executed against the two Python programs. All five test cases passed.

### A. Scholarship Program Test Cases

| Test ID | Test scenario | Input / condition | Expected result | Actual result |
|---|---|---|---|---|
| SCH-01 | Full scholarship | Marks 92%, attendance 90%, income Rs. 45,000 | Eligible; Full Scholarship | PASS |
| SCH-02 | Multiple eligibility failures | Marks 70%, attendance 80%, income Rs. 60,000 | Not eligible; all three reasons displayed | PASS |
| SCH-03 | Boundary values | Marks 80%, attendance 85%, income Rs. 50,000 | Eligible; Partial Scholarship | PASS |

### B. Pharmacy Program Test Cases

| Test ID | Test scenario | Input / condition | Expected result | Actual result |
|---|---|---|---|---|
| PHA-01 | Multiple medicine sales | Paracetamol: 8 × Rs. 20; Cough Syrup: 5 × Rs. 150 | Revenue Rs. 910; one medicine needs restocking | PASS |
| PHA-02 | Quantity exceeds stock | Stock 5; enter quantity 8, then 4 | Reject 8, accept 4; sale amount Rs. 40 | PASS |

### Test Result Summary

| Program | Tests executed | Passed | Failed |
|---|---:|---:|---:|
| Scholarship System | 3 | 3 | 0 |
| Pharmacy System | 2 | 2 | 0 |
| **Total** | **5** | **5** | **0** |

**Overall Result: PASS**

Additional manual testing is recommended for invalid text input, empty names, negative values, and percentages outside the 0–100 range.

## 7. Author Details

| Detail | Information |
|---|---|
| GitHub Username | `muhammadalhatahir` |
| GitHub Repository | `python-conditions-loops-assessment` |
| Email | `muhammadtalhatahir01@gmail.com` |

**Important:** Replace `YOUR_EMAIL_ADDRESS` with the email address associated with your GitHub account before submitting the project.

## Git Commit Message

Keep commit summaries clear and fewer than 50 characters.

Suggested commit message:

```text
Add scholarship and pharmacy programs
```
