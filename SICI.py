# interest_calculator.py
# Simple & Compound Interest Calculator
# Author: [Your Name]

def calculate_simple_interest(principal, rate, time):
    """
    Calculate Simple Interest
    Formula: SI = (P * R * T) / 100
    """
    return (principal * rate * time) / 100

def calculate_compound_interest(principal, rate, time, n=1):
    """
    Calculate Compound Interest
    Formula: CI = P * (1 + R/(100*n))^(n*T) - P
    n = number of times interest is compounded per year
    """
    return principal * (1 + rate/(100*n))**(n*time) - principal

def main():
    print("Welcome to the Interest Calculator!\n")
    
    try:
        principal = float(input("Enter the principal amount (₹): "))
        rate = float(input("Enter the annual interest rate (%): "))
        time = float(input("Enter the time period (in years): "))
    except ValueError:
        print("Please enter valid numeric values.")
        return

    print("\nChoose type of interest calculation:")
    print("1. Simple Interest")
    print("2. Compound Interest")
    
    choice = input("Enter 1 or 2: ")
    
    if choice == '1':
        interest = calculate_simple_interest(principal, rate, time)
        total_amount = principal + interest
        print("\n----- Simple Interest Results -----")
    elif choice == '2':
        try:
            n = int(input("Enter number of times interest is compounded per year (e.g., 1 for yearly, 4 for quarterly): "))
        except ValueError:
            print("Invalid input, defaulting to 1 (yearly).")
            n = 1
        interest = calculate_compound_interest(principal, rate, time, n)
        total_amount = principal + interest
        print("\n----- Compound Interest Results -----")
    else:
        print("Invalid choice. Exiting...")
        return

    print(f"Principal Amount: ₹{principal}")
    print(f"Interest Rate: {rate}% per year")
    print(f"Time Period: {time} years")
    if choice == '2':
        print(f"Compounded: {n} times per year")
    print(f"Interest: ₹{interest:.2f}")
    print(f"Total Amount (Principal + Interest): ₹{total_amount:.2f}")

if __name__ == "__main__":
    main()
