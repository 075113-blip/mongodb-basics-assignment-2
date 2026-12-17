use("retail_db");
db.orders.drop();

// 1. Insert cleaned documents
db.orders.insertMany([
  {
    "order_id": "ORD-1001",
    "customer_id": "CUST-101",
    "customer_snapshot": { "name": "Aarav Mehta", "city": "Gurugram", "tier": "Gold" },
    "order_date": "2026-11-02T10:15:00Z",
    "status": "DELIVERED",
    "payment_method": "UPI",
    "items": [
      { "product_id": "PROD-1", "sku": "SKU-EL-01", "name": "Wireless Mouse", "qty": 1, "unit_price": 1299.0 },
      { "product_id": "PROD-2", "sku": "SKU-BK-04", "name": "Database Systems Guide", "qty": 2, "unit_price": 850.0 }
    ],
    "total_amount": 2999.0
  },
  {
    "order_id": "ORD-1002",
    "customer_id": "CUST-102",
    "customer_snapshot": { "name": "Neha Kulkarni", "city": "Bengaluru", "tier": "Silver" },
    "order_date": "2026-11-05T14:30:00Z",
    "status": "SHIPPED",
    "payment_method": "CARD",
    "items": [
      { "product_id": "PROD-3", "sku": "SKU-AP-09", "name": "Cotton Crew T-Shirt", "qty": 2, "unit_price": 699.0 }
    ],
    "total_amount": 1398.0
  },
  {
    "order_id": "ORD-1003",
    "customer_id": "CUST-103",
    "customer_snapshot": { "name": "Rohan Verma", "city": "Mumbai", "tier": "Bronze" },
    "order_date": "2026-11-08T09:00:00Z",
    "status": "PLACED",
    "payment_method": "COD",
    "items": [
      { "product_id": "PROD-4", "sku": "SKU-HM-02", "name": "Ceramic Pour-Over Kettle", "qty": 1, "unit_price": 2450.0 }
    ],
    "total_amount": 2450.0
  },
  {
    "order_id": "ORD-1004",
    "customer_id": "CUST-104",
    "customer_snapshot": { "name": "Ananya Iyer", "city": "Chennai", "tier": "Gold" },
    "order_date": "2026-11-12T18:45:00Z",
    "status": "DELIVERED",
    "payment_method": "UPI",
    "items": [
      { "product_id": "PROD-1", "sku": "SKU-EL-01", "name": "Wireless Mouse", "qty": 2, "unit_price": 1299.0 }
    ],
    "total_amount": 2598.0
  },
  {
    "order_id": "ORD-1005",
    "customer_id": "CUST-105",
    "customer_snapshot": { "name": "Kabir Malhotra", "city": "Delhi", "tier": "Silver" },
    "order_date": "2026-11-18T00:00:00Z",
    "status": "DELIVERED",
    "payment_method": "UPI",
    "items": [
      { "product_id": "PROD-2", "sku": "SKU-BK-04", "name": "Database Systems Guide", "qty": 1, "unit_price": 850.0 }
    ],
    "total_amount": 850.0
  },
  {
    "order_id": "ORD-1006",
    "customer_id": "CUST-101",
    "customer_snapshot": { "name": "Aarav Mehta", "city": "Gurugram", "tier": "Gold" },
    "order_date": "2026-11-20T11:20:00Z",
    "status": "CANCELLED",
    "payment_method": "CARD",
    "items": [
      { "product_id": "PROD-4", "sku": "SKU-HM-02", "name": "Ceramic Pour-Over Kettle", "qty": 1, "unit_price": 2450.0 }
    ],
    "total_amount": 2450.0
  },
  {
    "order_id": "ORD-1007",
    "customer_id": "CUST-102",
    "customer_snapshot": { "name": "Neha Kulkarni", "city": "Bengaluru", "tier": "Silver" },
    "order_date": "2026-11-24T16:05:00Z",
    "status": "DELIVERED",
    "payment_method": "UNKNOWN",
    "items": [
      { "product_id": "PROD-3", "sku": "SKU-AP-09", "name": "Cotton Crew T-Shirt", "qty": 3, "unit_price": 699.0 }
    ],
    "total_amount": 2097.0
  },
  {
    "order_id": "ORD-1008",
    "customer_id": "CUST-104",
    "customer_snapshot": { "name": "Ananya Iyer", "city": "Chennai", "tier": "Gold" },
    "order_date": "2026-11-28T12:00:00Z",
    "status": "SHIPPED",
    "payment_method": "UPI",
    "items": [
      { "product_id": "PROD-2", "sku": "SKU-BK-04", "name": "Database Systems Guide", "qty": 2, "unit_price": 850.0 },
      { "product_id": "PROD-3", "sku": "SKU-AP-09", "name": "Cotton Crew T-Shirt", "qty": 1, "unit_price": 699.0 }
    ],
    "total_amount": 2399.0
  },
  {
    "order_id": "ORD-1009",
    "customer_id": "CUST-105",
    "customer_snapshot": { "name": "Kabir Malhotra", "city": "Delhi", "tier": "Silver" },
    "order_date": "2026-12-02T08:40:00Z",
    "status": "DELIVERED",
    "payment_method": "CARD",
    "items": [
      { "product_id": "PROD-1", "sku": "SKU-EL-01", "name": "Wireless Mouse", "qty": 1, "unit_price": 1299.0 }
    ],
    "total_amount": 1299.0
  },
  {
    "order_id": "ORD-1011",
    "customer_id": "CUST-103",
    "customer_snapshot": { "name": "Rohan Verma", "city": "Mumbai", "tier": "Bronze" },
    "order_date": "2026-12-10T19:30:00Z",
    "status": "DELIVERED",
    "payment_method": "UPI",
    "items": [
      { "product_id": "PROD-4", "sku": "SKU-HM-02", "name": "Ceramic Pour-Over Kettle", "qty": 1, "unit_price": 2450.0 }
    ],
    "total_amount": 2450.0
  }
]);

// 2. Counts
print("Total orders:", db.orders.countDocuments());
print("Delivered orders:", db.orders.countDocuments({ status: "DELIVERED" }));

// 3. Filter + Projection + Sort
print("High-value delivered orders (> 2000):");
db.orders.find(
  { status: "DELIVERED", total_amount: { $gt: 2000 } },
  { _id: 0, order_id: 1, "customer_snapshot.name": 1, total_amount: 1, order_date: 1 }
).sort({ total_amount: -1 }).forEach(printjson);

// 4. Relationship-aware query 1: Embedded line-item array with $elemMatch
print("Orders with PROD-1 and qty >= 2:");
db.orders.find(
  { items: { $elemMatch: { product_id: "PROD-1", qty: { $gte: 2 } } } },
  { _id: 0, order_id: 1, customer_id: 1, items: 1 }
).forEach(printjson);

// 5. Relationship-aware query 2: Group by referenced customer_id
print("Spend per customer_id (excluding CANCELLED):");
db.orders.aggregate([
  { $match: { status: { $ne: "CANCELLED" } } },
  {
    $group: {
      _id: "$customer_id",
      customer_name: { $first: "$customer_snapshot.name" },
      tier: { $first: "$customer_snapshot.tier" },
      order_count: { $sum: 1 },
      total_spent: { $sum: "$total_amount" }
    }
  },
  { $sort: { total_spent: -1 } }
]).forEach(printjson);