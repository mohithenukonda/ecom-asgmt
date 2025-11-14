import sqlite3
from pathlib import Path


QUERY = """
SELECT
    Customers.first_name || ' ' || Customers.last_name AS customer_name,
    Products.name AS product_name,
    Order_Items.quantity AS quantity
FROM Order_Items
JOIN Orders ON Orders.id = Order_Items.order_id
JOIN Customers ON Customers.id = Orders.customer_id
JOIN Products ON Products.id = Order_Items.product_id
ORDER BY customer_name, product_name;
"""


def run_query(db_path: Path) -> None:
    if not db_path.exists():
        raise FileNotFoundError(f"Database not found at {db_path}")

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(QUERY)
        rows = cursor.fetchall()

        if not rows:
            print("No results found.")
            return

        print(f"{'Customer':<25} {'Product':<35} {'Qty':>5}")
        print("-" * 70)
        for customer_name, product_name, quantity in rows:
            print(f"{customer_name:<25} {product_name:<35} {quantity:>5}")


def main() -> None:
    project_root = Path(__file__).resolve().parent
    db_path = project_root / "ecom.db"
    run_query(db_path)


if __name__ == "__main__":
    main()

