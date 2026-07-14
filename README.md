# Small Business Sales Calculator with Profit Tracking

A simple Python command-line application that helps small business owners record product sales, calculate revenue, calculate total cost, track profit or loss, and generate a complete business sales report.

## Project Overview

The Small Business Sales Calculator is designed for small shops, traders, students, and beginner programmers who want a simple way to calculate sales performance.

For every product entered, the program records:

- Product name
- Selling price
- Cost price
- Quantity sold
- Total revenue
- Total cost
- Profit or loss

After all products have been entered, the program displays a complete sales report and an overall summary.

## Features

- Records multiple products
- Calculates revenue automatically
- Calculates total product cost
- Calculates profit or loss
- Warns the user when a product is sold at a loss
- Rejects invalid numeric input
- Prevents zero and negative values
- Displays individual product reports
- Displays total revenue, total cost, and net profit
- Uses functions, loops, conditions, lists, tuples, and exception handling

## Business Formulas

The application uses the following formulas:

```text
Revenue = Selling Price × Quantity Sold

Total Cost = Cost Price × Quantity Sold

Profit = Revenue − Total Cost
```

If the profit is negative, the business made a loss on that product.

## Technologies Used

- Python 3
- Command-line interface
- No external libraries required

## Project Structure

```text
small-business-sales-calculator/
│
├── business_sales_calculator.py
└── README.md
```

## Requirements

Before running the application, make sure Python 3 is installed on your computer.

Check your Python version with:

```bash
python --version
```

On some computers, use:

```bash
python3 --version
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/small-business-sales-calculator.git
```

### 2. Open the project folder

```bash
cd small-business-sales-calculator
```

### 3. Run the program

On Windows:

```bash
python business_sales_calculator.py
```

On macOS or Linux:

```bash
python3 business_sales_calculator.py
```

## How to Use the Program

1. Start the application.
2. Enter the product name.
3. Enter the selling price for one unit.
4. Enter the cost price for one unit.
5. Enter the quantity sold.
6. The program calculates the product revenue, cost, and profit.
7. Choose whether to add another product.
8. Enter `no` when finished.
9. The program displays the complete business sales report.

## Example Input

```text
Enter product name: Rice
Enter selling price: 250
Enter cost price: 200
Enter quantity sold: 10

Add another product? (yes/no): yes

Enter product name: Sugar
Enter selling price: 120
Enter cost price: 100
Enter quantity sold: 5

Add another product? (yes/no): no
```

## Example Output

```text
========== BUSINESS SALES REPORT ==========

Product: Rice
Selling Price: Le 250.0
Cost Price: Le 200.0
Quantity Sold: 10
Revenue: Le 2500.0
Cost: Le 2000.0
Profit: Le 500.0
------------------------------------------

Product: Sugar
Selling Price: Le 120.0
Cost Price: Le 100.0
Quantity Sold: 5
Revenue: Le 600.0
Cost: Le 500.0
Profit: Le 100.0
------------------------------------------

============= SUMMARY =============
Total Revenue: Le 3100.0
Total Cost: Le 2500.0
Net Profit: Le 600.0
==================================
```

## Main Functions

### `calculate_revenue(price, quantity)`

Calculates the total selling amount for a product.

```python
revenue = price * quantity
```

### `calculate_cost(cost_price, quantity)`

Calculates the total cost of the products sold.

```python
cost = cost_price * quantity
```

### `display_report(records)`

Displays every product record and calculates the overall business totals.

### `main()`

Controls the main program workflow, accepts user input, validates values, stores product records, and calls the report function.

## Programming Concepts Demonstrated

This project demonstrates the following Python concepts:

- Functions
- Variables
- Data types
- Arithmetic operators
- Conditional statements
- `while` loops
- `for` loops
- Lists
- Tuples
- User input
- Formatted output
- Exception handling with `try` and `except`
- Input validation

## Input Validation

The program handles common input errors.

It rejects:

- Letters entered where numbers are required
- Zero selling prices
- Zero cost prices
- Zero quantities
- Negative prices
- Negative quantities

Example:

```text
Invalid input! Please enter correct numbers.
```

## Possible Future Improvements

The project can later be improved by adding:

- A Tkinter graphical user interface
- A database for permanent record storage
- Date and time for each sale
- Product categories
- Stock management
- Customer records
- Receipt generation
- CSV or Excel export
- Daily, weekly, and monthly reports
- User login and authentication
- Sales charts and dashboards

## Purpose of the Project

This project was developed to demonstrate how Python can be used to solve a basic real-world business problem. It is suitable for beginner programming assignments, demonstrations, and small business profit calculations.

## Author

**Albert Bashiru Deen**

## License

This project is available for educational use. You may modify and improve it for learning, school assignments, or personal business use.
