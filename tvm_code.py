

import math

HISTORY_FILE = "tvm_history.txt"

def save_to_file(record):
    """Append a calculation record to the history file."""
    f = open(HISTORY_FILE, "a")
    f.write(record + "\n")
    f.close()

def load_history():
    """Read all past calculations from the history file."""
    try:
        f = open(HISTORY_FILE, "r")
        lines = f.readlines()
        f.close()
        return lines
    except FileNotFoundError:
        return []

calculation_stack = []

def stack_push(item):
    """Push a calculation onto the stack."""
    if len(calculation_stack) == 5:
        calculation_stack.pop(0)
    calculation_stack.append(item)

def stack_pop():
    """Pop the most recent calculation from the stack."""
    if len(calculation_stack) == 0:
        print("Stack is empty. No recent calculations.")
        return None
    return calculation_stack.pop()

def stack_peek():
    """View the top of the stack without removing it."""
    if len(calculation_stack) == 0:
        return None
    return calculation_stack[-1]

def display_stack():
    """Display all items currently in the stack."""
    if len(calculation_stack) == 0:
        print("  No recent calculations in memory.")
    else:
        print("  (Most recent first)")
        for i in range(len(calculation_stack) - 1, -1, -1):
            print(" ", calculation_stack[i])

def linear_search(history_list, keyword):
    """Search through history lines for a keyword. Returns matching lines."""
    results = []
    for i in range(len(history_list)):
        if keyword.upper() in history_list[i].upper():
            results.append(history_list[i].strip())
    return results

def get_compounding_label(n):
    """Return a readable label for compounding frequency."""
    labels = {1: "Annually", 2: "Semi-Annually", 4: "Quarterly",
              12: "Monthly", 365: "Daily"}
    if n in labels:
        return labels[n]
    return str(n) + "x per year"

def calculate_future_value(pv, r, n, t):
    """
    FV = PV * (1 + r/n) ^ (n * t)
    pv = Present Value
    r  = Annual interest rate (as decimal, e.g. 0.07 for 7%)
    n  = Compounding frequency per year
    t  = Time in years
    """
    fv = pv * (1 + r / n) ** (n * t)
    return round(fv, 2)

def calculate_present_value(fv, r, n, t):
    """
    PV = FV / (1 + r/n) ^ (n * t)
    fv = Future Value
    r  = Discount rate (as decimal)
    n  = Compounding frequency per year
    t  = Time in years
    """
    pv = fv / (1 + r / n) ** (n * t)
    return round(pv, 2)

def calculate_ear(r, n):
    """
    EAR = (1 + r/n) ^ n  -  1
    Effective Annual Rate — the real annual return after compounding.
    """
    ear = (1 + r / n) ** n - 1
    return round(ear * 100, 4)

def rule_of_72(rate_percent):
    """
    Doubling Time = 72 / r%
    Estimates how many years it takes to double an investment.
    """
    return round(72 / rate_percent, 1)

def format_currency(amount):
    """Format a number as currency with commas."""
    return "Rs. {:,.2f}".format(amount)

def get_positive_float(prompt):
    """Keep asking until the user gives a valid positive number."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("  Please enter a number greater than 0.")
            else:
                return value
        except ValueError:
            print("  Invalid input. Please enter a number.")

def get_compounding_choice():
    """Display compounding options and return the chosen frequency (int)."""
    print("\n  Compounding Frequency:")
    print("  1 = Annually")
    print("  2 = Semi-Annually")
    print("  3 = Quarterly")
    print("  4 = Monthly")
    print("  5 = Daily")
    options = {1: 1, 2: 2, 3: 4, 4: 12, 5: 365}
    while True:
        try:
            choice = int(input("  Enter choice (1-5): "))
            if choice in options:
                return options[choice]
            else:
                print("  Please enter a number between 1 and 5.")
        except ValueError:
            print("  Invalid input.")

def future_value_menu():
    """Handle the Future Value calculation."""
    print("\n" + "="*52)
    print("  FUTURE VALUE CALCULATOR")
    print("  Formula: FV = PV * (1 + r/n) ^ (n * t)")
    print("="*52)

    pv   = get_positive_float("  Enter Present Value (PV) in Rs.: ")
    rate = get_positive_float("  Enter Annual Interest Rate (e.g. 7 for 7%): ")
    t    = get_positive_float("  Enter Time Period in Years: ")
    n    = get_compounding_choice()

    r  = rate / 100
    fv = calculate_future_value(pv, r, n, t)

    interest = round(fv - pv, 2)
    growth   = round(((fv / pv) - 1) * 100, 2)
    ear      = calculate_ear(r, n)
    doubling = rule_of_72(rate)
    label    = get_compounding_label(n)

    print("\n" + "-"*52)
    print("  RESULT")
    print("-"*52)
    print("  Future Value         :", format_currency(fv))
    print("  Principal (PV)       :", format_currency(pv))
    print("  Interest Earned      :", format_currency(interest))
    print("  Total Growth         :", str(growth) + "%")
    print("  Compounding          :", label)
    print("  Effective Annual Rate:", str(ear) + "%")
    print("  Rule of 72 (Doubling):", str(doubling), "years")
    print("-"*52)

    record = "FV | PV=" + str(pv) + " | Rate=" + str(rate) + "% | t=" + str(t) + "yr | n=" + label + " | FV=" + str(fv)
    stack_push(record)
    save_to_file(record)
    print("  (Calculation saved to history)")

def present_value_menu():
    """Handle the Present Value calculation."""
    print("\n" + "="*52)
    print("  PRESENT VALUE CALCULATOR")
    print("  Formula: PV = FV / (1 + r/n) ^ (n * t)")
    print("="*52)

    fv   = get_positive_float("  Enter Future Value (FV) in Rs.: ")
    rate = get_positive_float("  Enter Discount Rate (e.g. 7 for 7%): ")
    t    = get_positive_float("  Enter Time Period in Years: ")
    n    = get_compounding_choice()

    r  = rate / 100
    pv = calculate_present_value(fv, r, n, t)

    discounted   = round(fv - pv, 2)
    disc_pct     = round((discounted / fv) * 100, 2)
    disc_factor  = round(pv / fv, 6)
    ear          = calculate_ear(r, n)
    label        = get_compounding_label(n)

    print("\n" + "-"*52)
    print("  RESULT")
    print("-"*52)
    print("  Present Value        :", format_currency(pv))
    print("  Future Value (FV)    :", format_currency(fv))
    print("  Amount Discounted    :", format_currency(discounted))
    print("  Discount %           :", str(disc_pct) + "%")
    print("  Discount Factor      :", str(disc_factor))
    print("  Compounding          :", label)
    print("  Effective Annual Rate:", str(ear) + "%")
    print("-"*52)

    record = "PV | FV=" + str(fv) + " | Rate=" + str(rate) + "% | t=" + str(t) + "yr | n=" + label + " | PV=" + str(pv)
    stack_push(record)
    save_to_file(record)
    print("  (Calculation saved to history)")

def formulae_menu():
    """Display the formulae reference table."""
    print("\n" + "="*52)
    print("  FORMULAE REFERENCE")
    print("="*52)
    print("  Future Value")
    print("    FV = PV * (1 + r/n) ^ (n * t)")
    print()
    print("  Present Value")
    print("    PV = FV / (1 + r/n) ^ (n * t)")
    print()
    print("  Effective Annual Rate")
    print("    EAR = (1 + r/n) ^ n  -  1")
    print()
    print("  Rule of 72")
    print("    Doubling Time = 72 / r%")
    print()
    print("  Where:")
    print("    PV = Present Value")
    print("    FV = Future Value")
    print("    r  = Annual rate (decimal)")
    print("    n  = Compounding frequency per year")
    print("    t  = Time in years")
    print("="*52)

def recent_calculations_menu():
    """Show the stack of recent calculations."""
    print("\n" + "="*52)
    print("  RECENT CALCULATIONS (Stack — Last 5)")
    print("="*52)
    display_stack()
    print("="*52)

def search_history_menu():
    """Search past calculations using linear search."""
    print("\n" + "="*52)
    print("  SEARCH HISTORY (Linear Search)")
    print("="*52)
    history = load_history()
    if len(history) == 0:
        print("  No history found.")
        return
    keyword = input("  Enter search keyword (e.g. FV, PV, Monthly): ")
    results = linear_search(history, keyword)
    if len(results) == 0:
        print("  No matching records found.")
    else:
        print("  Found", len(results), "result(s):")
        for line in results:
            print(" ", line)
    print("="*52)

def main():
    print("\n" + "="*52)
    print("       TVM CALCULATOR")
    print("       Time Value of Money")
    print("       A Project by Ashish Ambashankar")
    print("="*52)

    while True:
        print("\n  MAIN MENU")
        print("  1. Calculate Future Value (FV)")
        print("  2. Calculate Present Value (PV)")
        print("  3. View Formulae")
        print("  4. View Recent Calculations")
        print("  5. Search History")
        print("  6. Exit")

        choice = input("\n  Enter your choice (1-6): ").strip()

        if choice == "1":
            future_value_menu()
        elif choice == "2":
            present_value_menu()
        elif choice == "3":
            formulae_menu()
        elif choice == "4":
            recent_calculations_menu()
        elif choice == "5":
            search_history_menu()
        elif choice == "6":
            print("\n  Thank you for using TVM Calculator.")
            print("  — Ashish Ambashankar\n")
            break
        else:
            print("  Invalid choice. Please enter 1 to 6.")
main()
