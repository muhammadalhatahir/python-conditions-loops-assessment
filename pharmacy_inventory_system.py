"""
Smart Pharmacy Inventory and Sales System
Processes medicine sales and calculates daily revenue.
"""

def get_non_negative_number(prompt, allow_zero=True):
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or (not allow_zero and value == 0):
                qualifier = "greater than zero" if not allow_zero else "zero or greater"
                print(f"Error: enter a number {qualifier}.")
                continue
            return value
        except ValueError:
            print("Error: please enter a valid number.")


def get_non_negative_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Error: enter a whole number zero or greater.")
                continue
            return value
        except ValueError:
            print("Error: please enter a valid whole number.")


def get_medicine_name(prompt):
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Error: medicine name cannot be empty.")


def main():
    print("=" * 55)
    print("          SMART PHARMACY INVENTORY AND SALES")
    print("=" * 55)

    while True:
        medicine_count = get_non_negative_integer("How many medicines will be processed? ")
        if medicine_count > 0:
            break
        print("Please enter at least 1 medicine.")

    total_revenue = 0.0
    restock_count = 0

    # range() runs the processing block once for each medicine.
    for medicine_number in range(1, medicine_count + 1):
        print(f"\n--- Medicine {medicine_number} of {medicine_count} ---")

        medicine_name = get_medicine_name("Medicine name: ")
        stock = get_non_negative_integer("Available stock (units): ")
        unit_price = get_non_negative_number("Price per unit (Rs.): ")

        # Sold quantity cannot exceed available stock.
        while True:
            quantity_sold = get_non_negative_integer("Quantity sold (units): ")
            if quantity_sold <= stock:
                break
            print(f"Error: only {stock} unit(s) are available. Enter a valid quantity.")

        sale_amount = quantity_sold * unit_price
        remaining_stock = stock - quantity_sold

        # Accumulator keeps the running total of all medicine sales.
        total_revenue += sale_amount

        print(f"Sale amount       : Rs. {sale_amount:,.2f}")
        print(f"Remaining stock   : {remaining_stock} unit(s)")

        if remaining_stock < 10:
            print(f"LOW-STOCK WARNING: {medicine_name} needs restocking.")
            restock_count += 1
        else:
            print("Stock status      : Sufficient")

    print("\n" + "=" * 55)
    print("                  DAILY SALES REPORT")
    print("=" * 55)
    print(f"Medicines processed       : {medicine_count}")
    print(f"Total revenue             : Rs. {total_revenue:,.2f}")
    print(f"Medicines needing restock : {restock_count}")
    print("=" * 55)


if __name__ == "__main__":
    main()
