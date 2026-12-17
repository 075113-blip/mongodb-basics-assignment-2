import json
import random
from datetime import datetime, timezone

rng = random.Random(42)

PRODUCTS = {
    "PROD-1": {"sku": "SKU-EL-01", "name": "Wireless Mouse", "category": "Electronics", "unit_price": 1299.0},
    "PROD-2": {"sku": "SKU-BK-04", "name": "Database Systems Guide", "category": "Books", "unit_price": 850.0},
    "PROD-3": {"sku": "SKU-AP-09", "name": "Cotton Crew T-Shirt", "category": "Apparel", "unit_price": 699.0},
    "PROD-4": {"sku": "SKU-HM-02", "name": "Ceramic Pour-Over Kettle", "category": "Home", "unit_price": 2450.0},
}

RAW_ORDERS = [
    {
        "order_id": "ORD-1001",
        "customer_id": "CUST-101",
        "customer_snapshot": {"name": "Aarav Mehta", "city": "Gurugram", "tier": "gold"},
        "order_date": "2026-11-02T10:15:00Z",
        "status": "DELIVERED",
        "payment_method": "UPI",
        "items": [
            {"product_id": "PROD-1", "sku": "SKU-EL-01", "name": "Wireless Mouse", "qty": 1, "unit_price": 1299.0},
            {"product_id": "PROD-2", "sku": "SKU-BK-04", "name": "Database Systems Guide", "qty": 2, "unit_price": 850.0},
        ],
        "total_amount": 2999.0,
    },
    {
        "order_id": "ORD-1002",
        "customer_id": "CUST-102",
        "customer_snapshot": {"name": "Neha Kulkarni", "city": "Bengaluru", "tier": "SILVER "},
        "order_date": "2026-11-05T14:30:00Z",
        "status": "SHIPPED",
        "payment_method": "CARD",
        "items": [
            {"product_id": "PROD-3", "sku": "SKU-AP-09", "name": "Cotton Crew T-Shirt", "qty": 2, "unit_price": 699.0}
        ],
        "total_amount": 1398.0,
    },
    {
        "order_id": "ORD-1003",
        "customer_id": "CUST-103",
        "customer_snapshot": {"name": "Rohan Verma", "city": "Mumbai", "tier": "Bronze"},
        "order_date": "2026-11-08T09:00:00Z",
        "status": "PLACED",
        "payment_method": "COD",
        "items": [
            {"product_id": "PROD-4", "sku": "SKU-HM-02", "name": "Ceramic Pour-Over Kettle", "qty": 1, "unit_price": 2450.0}
        ],
        "total_amount": 2450.0,
    },
    {
        "order_id": "ORD-1003",
        "customer_id": "CUST-103",
        "customer_snapshot": {"name": "Rohan Verma", "city": "Mumbai", "tier": "Bronze"},
        "order_date": "2026-11-08T09:00:00Z",
        "status": "PLACED",
        "payment_method": "COD",
        "items": [
            {"product_id": "PROD-4", "sku": "SKU-HM-02", "name": "Ceramic Pour-Over Kettle", "qty": 1, "unit_price": 2450.0}
        ],
        "total_amount": 2450.0,
    },
    {
        "order_id": "ORD-1004",
        "customer_id": "CUST-104",
        "customer_snapshot": {"name": "Ananya Iyer", "city": "Chennai", "tier": "Gold"},
        "order_date": "2026-11-12T18:45:00Z",
        "status": "DELIVERED",
        "payment_method": "UPI",
        "items": [
            {"product_id": "PROD-1", "sku": "SKU-EL-01", "name": "Wireless Mouse", "qty": 2, "unit_price": 1299.0}
        ],
        "total_amount": 2598.0,
    },
    {
        "order_id": "ORD-1005",
        "customer_id": "CUST-105",
        "customer_snapshot": {"name": "Kabir Malhotra", "city": "Delhi", "tier": "Silver"},
        "order_date": "18-11-2026",
        "status": "DELIVERED",
        "payment_method": "UPI",
        "items": [
            {"product_id": "PROD-2", "sku": "SKU-BK-04", "name": "Database Systems Guide", "qty": 1, "unit_price": 850.0}
        ],
        "total_amount": 850.0,
    },
    {
        "order_id": "ORD-1006",
        "customer_id": "CUST-101",
        "customer_snapshot": {"name": "Aarav Mehta", "city": "Gurugram", "tier": "Gold"},
        "order_date": "2026-11-20T11:20:00Z",
        "status": "CANCELLED",
        "payment_method": "CARD",
        "items": [
            {"product_id": "PROD-4", "sku": "SKU-HM-02", "name": "Ceramic Pour-Over Kettle", "qty": -1, "unit_price": 2450.0}
        ],
        "total_amount": -2450.0,
    },
    {
        "order_id": "ORD-1007",
        "customer_id": "CUST-102",
        "customer_snapshot": {"name": "Neha Kulkarni", "city": "Bengaluru", "tier": "Silver"},
        "order_date": "2026-11-24T16:05:00Z",
        "status": "DELIVERED",
        "payment_method": None,
        "items": [
            {"product_id": "PROD-3", "sku": "SKU-AP-09", "name": "Cotton Crew T-Shirt", "qty": 3, "unit_price": 699.0}
        ],
        "total_amount": 2097.0,
    },
    {
        "order_id": "ORD-1008",
        "customer_id": "CUST-104",
        "customer_snapshot": {"name": "Ananya Iyer", "city": "Chennai", "tier": "Gold"},
        "order_date": "2026-11-28T12:00:00Z",
        "status": "SHIPPED",
        "payment_method": "UPI",
        "items": [
            {"product_id": "PROD-2", "sku": "SKU-BK-04", "name": "Database Systems Guide", "qty": 2, "unit_price": 850.0},
            {"product_id": "PROD-3", "sku": "SKU-AP-09", "name": "Cotton Crew T-Shirt", "qty": 1, "unit_price": 699.0},
        ],
        "total_amount": 2399.0,
    },
    {
        "order_id": "ORD-1009",
        "customer_id": "CUST-105",
        "customer_snapshot": {"name": "Kabir Malhotra", "city": "Delhi", "tier": "Silver"},
        "order_date": "2026-12-02T08:40:00Z",
        "status": "DELIVERED",
        "payment_method": "CARD",
        "items": [
            {"product_id": "PROD-1", "sku": "SKU-EL-01", "name": "Wireless Mouse", "qty": 1, "unit_price": "1299.0"}
        ],
        "total_amount": 1299.0,
    },
    {
        "order_id": "ORD-1010",
        "customer_id": "CUST-101",
        "customer_snapshot": {"name": "Aarav Mehta", "city": "Gurugram", "tier": "Gold"},
        "order_date": "2026-12-05T15:10:00Z",
        "status": "PLACED",
        "payment_method": "UPI",
        "items": [
            {"product_id": "PROD-999", "sku": "SKU-XX-99", "name": "Unknown Gadget", "qty": 1, "unit_price": 999.0}
        ],
        "total_amount": 999.0,
    },
    {
        "order_id": "ORD-1011",
        "customer_id": "CUST-103",
        "customer_snapshot": {"name": "Rohan Verma", "city": "Mumbai", "tier": "Bronze"},
        "order_date": "2026-12-10T19:30:00Z",
        "status": "DELIVERED",
        "payment_method": "UPI",
        "items": [
            {"product_id": "PROD-4", "sku": "SKU-HM-02", "name": "Ceramic Pour-Over Kettle", "qty": 1, "unit_price": 2450.0}
        ],
        "total_amount": 2450.0,
    },
]

def normalize_date(date_str: str) -> str:
    if "T" in date_str and date_str.endswith("Z"):
        return date_str
    parsed = datetime.strptime(date_str, "%d-%m-%Y").replace(tzinfo=timezone.utc)
    return parsed.strftime("%Y-%m-%dT%H:%M:%SZ")

def clean_orders(raw_docs: list[dict]) -> tuple[list[dict], list[tuple[str, str]]]:
    seen_ids = set()
    cleaned = []
    removed = []

    for doc in raw_docs:
        oid = doc["order_id"]
        if oid in seen_ids:
            removed.append((oid, "Duplicate order_id"))
            continue
        seen_ids.add(oid)

        if any(item["product_id"] not in PRODUCTS for item in doc["items"]):
            removed.append((oid, "Broken product_id reference"))
            continue

        record = json.loads(json.dumps(doc))
        record["customer_snapshot"]["tier"] = record["customer_snapshot"]["tier"].strip().capitalize()
        record["order_date"] = normalize_date(record["order_date"])

        if not record.get("payment_method"):
            record["payment_method"] = "UNKNOWN"

        total = 0.0
        for item in record["items"]:
            qty = abs(int(item["qty"]))
            if qty == 0:
                qty = 1
            price = float(item["unit_price"])
            item["qty"] = qty
            item["unit_price"] = price
            total += qty * price

        record["total_amount"] = round(total, 2)
        cleaned.append(record)

    return cleaned, removed

def main() -> None:
    with open("orders_raw.json", "w", encoding="utf-8") as f_raw:
        json.dump(RAW_ORDERS, f_raw, indent=2)

    cleaned, removed = clean_orders(RAW_ORDERS)

    with open("orders_clean.json", "w", encoding="utf-8") as f_clean:
        json.dump(cleaned, f_clean, indent=2)

    print(f"Raw count: {len(RAW_ORDERS)} | Clean count: {len(cleaned)} | Removed: {len(removed)}")
    for oid, reason in removed:
        print(f"  - {oid}: {reason}")

if __name__ == "__main__":
    main()