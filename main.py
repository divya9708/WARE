
def reconcile_inventory():
    products = []

    n = int(input("Enter number of products: "))

    if n <= 0:
        print("Invalid number of products.")
        return

    minimum_stock = 10

    for i in range(n):
        print(f"\nProduct {i + 1}")

        name = input("Enter product name: ")

        try:
            opening = int(input("Enter opening stock: "))
            incoming = int(input("Enter incoming quantity: "))
            dispatched = int(input("Enter dispatched quantity: "))
            actual_closing = int(input("Enter actual closing stock: "))
        except ValueError:
            print("Invalid input. Enter whole numbers only.")
            continue

        if min(opening, incoming, dispatched, actual_closing) < 0:
            print("Invalid quantities. Negative values are not allowed.")
            continue

        if dispatched > opening + incoming:
            print("Warning: Dispatch exceeds available stock.")
        
        expected_closing = opening + incoming - dispatched

        discrepancy = actual_closing - expected_closing

        replenishment = max(0, minimum_stock - actual_closing)

        if discrepancy < 0:
            status = "Stock Shortage"
        elif discrepancy > 0:
            status = "Excess Stock"
        else:
            status = "Stock Matched"

        products.append({
            "name": name,
            "opening": opening,
            "incoming": incoming,
            "dispatched": dispatched,
            "expected": expected_closing,
            "actual": actual_closing,
            "discrepancy": discrepancy,
            "status": status,
            "replenishment": replenishment
        })

    print("\n========== INVENTORY RECONCILIATION REPORT ==========")

    for product in products:
        print(f"\nProduct: {product['name']}")
        print(f"Opening Stock: {product['opening']}")
        print(f"Incoming Stock: {product['incoming']}")
        print(f"Dispatched Stock: {product['dispatched']}")
        print(f"Expected Closing Stock: {product['expected']}")
        print(f"Actual Closing Stock: {product['actual']}")
        print(f"Discrepancy: {product['discrepancy']}")
        print(f"Status: {product['status']}")
        print(f"Replenishment Required: {product['replenishment']}")

    print("\n========== SUMMARY ==========")

    print("Total products processed:", len(products))
    print("Products with shortage:",
          sum(1 for p in products if p["discrepancy"] < 0))
    print("Products with excess stock:",
          sum(1 for p in products if p["discrepancy"] > 0))
    print("Products matched:",
          sum(1 for p in products if p["discrepancy"] == 0))
    print("Total replenishment required:",
          sum(p["replenishment"] for p in products))


reconcile_inventory()
