import sqlite3
from pathlib import Path


SQL_FILES = [
    "schema.sql",
    "data_products.sql",
    "data_customers.sql",
    "data_orders.sql",
    "data_order_items.sql",
]


def load_sql(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"SQL file not found: {path}")
    return path.read_text(encoding="utf-8")


def execute_sql_files(db_path: Path, sql_dir: Path) -> None:
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        for filename in SQL_FILES:
            sql_path = sql_dir / filename
            sql_script = load_sql(sql_path)
            cursor.executescript(sql_script)
        conn.commit()


def main() -> None:
    project_root = Path(__file__).resolve().parent
    db_path = project_root / "ecom.db"
    execute_sql_files(db_path, project_root)
    print(f"Database seeded successfully at {db_path}")


if __name__ == "__main__":
    main()

