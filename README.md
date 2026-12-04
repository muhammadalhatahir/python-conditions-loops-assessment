# Python Conditions and Loops Assessment

A beginner-friendly Python project containing two separate command-line programs. The first uses conditional statements to evaluate student scholarship eligibility. The second uses loops, counters, and an accumulator to process pharmacy inventory and daily sales.

## Project Structure

```text
python-conditions-loops-assessment/
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

## Program 1: Student Scholarship Eligibility System

The program asks for a student's name, marks percentage, attendance percentage, and monthly family income.

### Eligibility rules

A student qualifies when all three conditions are met:

- Marks are at least 80%.
- Attendance is at least 85%.
- Monthly family income is Rs. 50,000 or less.

Eligible students receive:

- **Full Scholarship:** marks are 90% or higher.
- **Partial Scholarship:** marks are from 80% to below 90%.

If the student is not eligible, the report lists every condition that was not met.

### Input validation

- Student name cannot be empty.
- Marks and attendance must be between 0 and 100.
- Income cannot be negative.
- Non-numeric percentage and income entries are rejected.

## Program 2: Smart Pharmacy Inventory and Sales System

The program asks how many medicines to process, then uses a `for` loop to collect each medicine's name, stock, unit price, and quantity sold.

For every medicine, it:

- Checks that the quantity sold does not exceed available stock.
- Calculates the sale amount and remaining stock.
- Displays a low-stock warning when remaining stock is below 10 units.
- Adds the sale amount to the total revenue.
- Counts medicines that need restocking.

The final report displays the number of medicines processed, total revenue, and number of medicines needing restock.

## Python Concepts Used

- `input()` and `print()`
- Variables and meaningful variable names
- Data types: strings, integers, and floating-point numbers
- Type conversion with `int()` and `float()`
- Conditional statements: `if`, `elif`, and `else`
- `for` loops and `range()`
- `while` loops for input validation
- Conditions inside loops
- Arithmetic operators: `+`, `-`, and `*`
- Counters and accumulators
- Functions and `try/except` for handling invalid input

## Requirements

- Python 3.8 or newer
- No third-party packages are required.

## How to Run

Open a terminal in the project directory.

Run the scholarship program:

```bash
python student_scholarship_system.py
```

Run the pharmacy program:

```bash
python pharmacy_inventory_system.py
```

On some systems, use `python3` instead of `python`.

## Sample Input and Output

### Scholarship program

**Sample input**

```text
Enter student name: Ayesha Khan
Enter marks percentage: 92
Enter attendance percentage: 90
Enter monthly family income (Rs.): 45000
```

**Sample output**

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

### Pharmacy program

**Sample input**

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

**Sample output**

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

## Testing Suggestions

Try additional cases to verify the conditions and validation:

- Scholarship: marks exactly 80%, 90%, and below 80%.
- Scholarship: attendance exactly 85% and below 85%.
- Scholarship: income exactly Rs. 50,000 and above Rs. 50,000.
- Scholarship: blank name, negative income, and percentages outside 0–100.
- Pharmacy: quantity sold equal to stock, quantity sold greater than stock, and remaining stock exactly 10.
- Pharmacy: invalid text for numeric fields, zero sales, and multiple medicines.

---

**Note:** The pharmacy program treats a remaining stock of fewer than 10 units as low stock. Exactly 10 units does not trigger the warning.
