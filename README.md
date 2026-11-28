# WARE

# Case Study 7: Warehouse Inventory Reconciliation

## 1. Problem Statement

Develop a Python program to compare opening stock, incoming
quantities, dispatched quantities, and actual closing stock
across multiple products. Identify discrepancies and calculate
replenishment requirements.

## 2. Objectives

- Record opening stock for multiple products.
- Record incoming and dispatched quantities.
- Calculate expected closing stock.
- Compare expected and actual closing stock.
- Identify shortages and excess stock.
- Calculate replenishment requirements.
- Generate an inventory report.

## 3. Assumptions

- Stock quantities cannot be negative.
- Expected closing stock = Opening + Incoming - Dispatched.
- Discrepancy = Actual closing - Expected closing.
- Minimum stock level is 10 units.
- Replenishment is calculated to restore stock to the minimum level.

## 4. Algorithm

1. Read the number of products.
2. Accept product details and stock quantities.
3. Validate the quantities.
4. Calculate expected closing stock.
5. Calculate the discrepancy.
6. Identify shortages, excess, or matched stock.
7. Calculate replenishment requirements.
8. Display the inventory reconciliation report.

## 5. Python Concepts Used

- Variables and data types
- Conditional statements
- For loops
- Lists
- Dictionaries
- Functions
- Arithmetic operations
- Input validation

## 6. Source Code

File name: warehouse_inventory.py

## 7. Test Cases

| Product | Opening | Incoming | Dispatched | Actual |
|---|---:|---:|---:|---:|
| Laptop | 50 | 20 | 30 | 40 |
| Mouse | 30 | 10 | 15 | 20 |
| Keyboard | 40 | 20 | 10 | 55 |
| Monitor | 15 | 5 | 10 | 5 |

## 8. Conclusion

This program demonstrates how Python can be used to manage
warehouse inventory, identify stock discrepancies, and
calculate replenishment requirements.
