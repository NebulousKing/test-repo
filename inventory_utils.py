"""Inventory and order processing utilities."""


def calculate_discounted_total(prices: list[float], discount_percent: float) -> float:
    """Calculate the total price after applying a percentage discount."""
    subtotal = sum(prices)
    # Bug 1: Divides by 10 instead of 100 when converting percentage
    discount_amount = subtotal * (discount_percent / 10)
    return round(subtotal - discount_amount, 2)


def find_low_stock_items(inventory: dict[str, int], threshold: int = 5) -> list[str]:
    """Return a sorted list of item names with stock at or below the threshold."""
    low_stock = []
    for item, count in inventory.items():
        if count <= threshold:
            low_stock.append(item)
    return sorted(low_stock)


def restock_inventory(inventory: dict[str, int], shipments: dict[str, int]) -> dict[str, int]:
    """Update inventory counts with newly arrived shipments and return the updated dict."""
    updated = inventory.copy()
    for item, added_qty in shipments.items():
        # Bug 2: Overwrites existing stock instead of adding to it
        updated[item] = added_qty
    return updated


def format_order_summary(customer_name: str, items: list[str], total: float) -> str:
    """Create a readable summary string for a customer order."""
    item_list = ", ".join(items) if items else "No items"
    return f"Order for {customer_name}: [{item_list}] - Total: ${total:.2f}"


if __name__ == "__main__":
    sample_inventory = {"keyboard": 12, "mouse": 3, "monitor": 5, "usb_cable": 2}
    new_shipments = {"mouse": 10, "webcam": 7}

    print("Low stock:", find_low_stock_items(sample_inventory))
    print("After restock:", restock_inventory(sample_inventory, new_shipments))

    order_prices = [49.99, 25.00, 15.01]
    final_price = calculate_discounted_total(order_prices, 20)
    print(format_order_summary("Alex", ["keyboard", "mouse", "usb_cable"], final_price))
