# Small Business Sales Calculator with Profit Tracking

# Function to calculate total selling amount
def calculate_revenue(price, quantity):
    return price * quantity

# Function to calculate total cost
def calculate_cost(cost_price, quantity):
    return cost_price * quantity

# Function to display full business report
def display_report(records):
    print("\n========== BUSINESS SALES REPORT ==========")

    total_revenue = 0
    total_cost = 0

    for item in records:
        name, selling_price, cost_price, quantity, revenue, cost, profit = item

        print(f"\nProduct: {name}")
        print(f"Selling Price: Le {selling_price}")
        print(f"Cost Price: Le {cost_price}")
        print(f"Quantity Sold: {quantity}")
        print(f"Revenue: Le {revenue}")
        print(f"Cost: Le {cost}")
        print(f"Profit: Le {profit}")
        print("------------------------------------------")

        total_revenue += revenue
        total_cost += cost

    total_profit = total_revenue - total_cost

    print("\n============= SUMMARY =============")
    print(f"Total Revenue: Le {total_revenue}")
    print(f"Total Cost: Le {total_cost}")
    print(f"Net Profit: Le {total_profit}")
    print("==================================")


# Main program
def main():
    records = []

    print("=== SMALL BUSINESS MANAGEMENT SYSTEM ===")

    while True:
        # Input section
        product_name = input("\nEnter product name: ")

        try:
            selling_price = float(input("Enter selling price: "))
            cost_price = float(input("Enter cost price: "))
            quantity = int(input("Enter quantity sold: "))
        except ValueError:
            print("Invalid input! Please enter correct numbers.")
            continue

        # Decision structure
        if selling_price <= 0 or cost_price <= 0 or quantity <= 0:
            print("Values must be greater than 0.")
            continue

        if selling_price < cost_price:
            print("Warning: You are making a LOSS on this product!")

        # Processing
        revenue = calculate_revenue(selling_price, quantity)
        cost = calculate_cost(cost_price, quantity)
        profit = revenue - cost

        # Store record
        records.append((
            product_name,
            selling_price,
            cost_price,
            quantity,
            revenue,
            cost,
            profit
        ))

        print(f"\nRecorded! Profit for {product_name}: Le {profit}")

        # Loop control
        choice = input("\nAdd another product? (yes/no): ").lower()

        if choice == "no":
            break
        elif choice != "yes":
            print("Invalid input, continuing...")

    # Output section
    display_report(records)


# Run program
main()