# Assignment 1: MongoDB Basics & Data Preparation (Retail Orders)

## 1. Dataset Creation & Generation Rules
- **Domain:** Retail / E-Commerce Orders (`retail_db.orders`)
- **What One Document Represents:** A single customer order at checkout, including customer identifier and summary snapshot, order status/payment/date metadata, and embedded line items.
- **Data Provenance:** **100% synthetic data** generated deterministically in Python via `generate_dataset.py`, with intentional messy/dirty records injected to demonstrate cleaning and validation.
- **Generation Rules:**
  - **Raw vs. Clean Count:** `12` raw order documents $\rightarrow$ `10` clean order documents after deduplication and broken-reference filtering.
  - **Order IDs:** `ORD-1001` through `ORD-1011` (`ORD-1003` duplicated in raw data).
  - **Customer IDs & Tiers:** `CUST-101` to `CUST-105`; loyalty tiers in `["Bronze", "Silver", "Gold"]` (`"gold"` and `"SILVER "` in raw data).
  - **Categories & Prices:** `"Electronics"`, `"Books"`, `"Apparel"`, and `"Home"` priced in INR (`₹`).
  - **Timestamps:** ISO-8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`), with one `"DD-MM-YYYY"` string in raw data.
  - **Order Status:** `"PLACED"`, `"SHIPPED"`, `"DELIVERED"`, `"CANCELLED"`.

## 2. Relationships & Document Design
- **Entities & Identifiers:**
  - **Order** (`order_id`, e.g. `"ORD-1001"`): Primary document in `retail_db.orders`.
  - **Customer** (`customer_id`, e.g. `"CUST-101"`): Referenced key plus a small `customer_snapshot` (`name`, `city`, `tier`).
  - **Product / Line Item** (`product_id`, e.g. `"PROD-1"`): Embedded inside `items[]` with historical `sku`, `name`, `qty`, and `unit_price`, while `product_id` links to the product catalog.

| Relationship | Cardinality | Design Choice | Rationale |
| :--- | :--- | :--- | :--- |
| **Customer $\rightarrow$ Orders** | `1:N` | Referenced (`customer_id`) + small embedded `customer_snapshot` | Avoids unbounded arrays on customers; supports fast order listing and customer-level grouping. |
| **Order $\rightarrow$ Line Items** | `1:N` (bounded) | Embedded array (`items[]`) | Line items belong to one order and are read together as part of the order. |
| **Product $\rightarrow$ Order Items** | `1:N` | Referenced (`product_id`) + `name`/`unit_price` snapshot | Preserves exact price/name at purchase time while keeping a catalog identifier. |

## 3. Data Dictionary

| Field Path | Meaning | Type | Units | Allowed Values | Missing Valid? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `order_id` | Unique order identifier | String | N/A | `ORD-\d+` (unique) | No |
| `customer_id` | Referenced customer identifier | String | N/A | Non-empty `CUST-\d+` | No |
| `customer_snapshot.name` | Customer name at order time | String | N/A | Non-empty text | No |
| `customer_snapshot.city` | Delivery city | String | N/A | Non-empty city | No |
| `customer_snapshot.tier` | Customer loyalty tier | String | N/A | `"Bronze"`, `"Silver"`, `"Gold"` | No |
| `order_date` | Order timestamp | String (ISO-8601) | UTC | `YYYY-MM-DDTHH:MM:SSZ` | No |
| `status` | Order fulfillment state | String | N/A | `"PLACED"`, `"SHIPPED"`, `"DELIVERED"`, `"CANCELLED"` | No |
| `payment_method` | Payment channel | String | N/A | `"UPI"`, `"CARD"`, `"COD"`, `"UNKNOWN"` | Yes (default `"UNKNOWN"`) |
| `items` | Line items in order | Array\<Object\> | Count | `>= 1` item objects | No |
| `items[].product_id` | Referenced product identifier | String | N/A | Valid `PROD-\d+` in catalog | No |
| `items[].sku` | Product SKU | String | N/A | Non-empty string | No |
| `items[].name` | Product title at checkout | String | N/A | Non-empty string | No |
| `items[].qty` | Item quantity | Number (Integer) | Units | `>= 1` | No |
| `items[].unit_price` | Price per unit at checkout | Number (Double) | INR (`₹`) | `> 0` | No |
| `total_amount` | Order total (`sum(qty * unit_price)`) | Number (Double) | INR (`₹`) | `> 0` | No |

## 4. Cleaning & Validation Log
- **Before Count:** `12` raw order documents (`orders_raw.json`).
- **After Count:** `10` clean order documents (`orders_clean.json`), `2` records removed (`ORD-1003` duplicate and `ORD-1010` broken product reference).

| Check | Findings | Fix Applied | Before $\rightarrow$ After |
| :--- | :--- | :--- | :--- |
| **Duplicates** | `ORD-1003` appeared twice. | Kept first occurrence by `order_id`. | `12` $\rightarrow$ `11` docs |
| **Broken References** | `ORD-1010` had `product_id: "PROD-999"` (not in catalog). | Removed `ORD-1010` to maintain referential integrity. | `11` $\rightarrow$ `10` docs |
| **Missing Values** | `ORD-1007` had `payment_method: null`. | Set to `"UNKNOWN"`. | `1` null fixed |
| **Inconsistent Types** | `ORD-1009` had `unit_price` as string `"1299.0"`. | Cast `unit_price` to `float` and `qty` to `int`. | `1` type fixed |
| **Dates** | `ORD-1005` had `"18-11-2026"`. | Converted to `"2026-11-18T00:00:00Z"`. | `1` date fixed |
| **Category/Case Variants** | `ORD-1001` had `"gold"`, `ORD-1002` had `"SILVER "`. | Trimmed and title-cased (`"Gold"`, `"Silver"`). | `2` values fixed |
| **Invalid Ranges** | `ORD-1006` had `qty: -1` and `total_amount: -2450.0`. | Fixed `qty` to `1` and recalculated `total_amount`. | `1` record corrected |

## 5. How to Run
1. Generate raw and clean JSON files:
   ```bash
   python generate_dataset.py
   ```
2. Run the MongoDB queries in `mongosh` and save output:
   ```bash
   mongosh < mongodb_queries.js > query_outputs.txt
   ```