import json
from datetime import datetime, timezone

with open("rides_raw.json", "r", encoding="utf-8") as f:
    raw_rides = json.load(f)

seen = set()
cleaned = []
log = []

for doc in raw_rides:
    rid = doc["ride_id"]
    if rid in seen:
        log.append((rid, "Removed duplicate ride_id"))
        continue
    seen.add(rid)

    if not doc.get("pickup_zone") or not doc.get("drop_zone"):
        log.append((rid, "Quarantined: missing pickup_zone or drop_zone"))
        continue

    d = dict(doc)
    ts = d["booking_ts"]
    if not ("T" in ts and ts.endswith("Z")):
        dt = datetime.strptime(ts, "%d-%m-%Y").replace(tzinfo=timezone.utc)
        d["booking_ts"] = dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        log.append((rid, "Normalized booking_ts to ISO-8601 UTC"))

    vt = d["vehicle_type"].strip()
    if vt.lower() == "ev bike":
        vt = "EV Bike"
    elif vt.lower() == "suv":
        vt = "SUV"
    else:
        vt = vt.capitalize()
    if vt != d["vehicle_type"]:
        log.append((rid, f"Normalized vehicle_type '{d['vehicle_type']}' -> '{vt}'"))
    d["vehicle_type"] = vt

    if d.get("payment_method"):
        pm_map = {"upi": "UPI", "card": "Card", "cash": "Cash", "wallet": "Wallet"}
        pm_clean = pm_map.get(str(d["payment_method"]).strip().lower(), d["payment_method"])
        if pm_clean != d["payment_method"]:
            log.append((rid, f"Normalized payment_method '{d['payment_method']}' -> '{pm_clean}'"))
        d["payment_method"] = pm_clean

    dist = float(d["distance_km"])
    if not isinstance(d["distance_km"], (int, float)):
        log.append((rid, "Cast distance_km from string to float"))
    d["distance_km"] = round(abs(dist), 1)

    fare = float(d["fare_inr"])
    if fare < 0:
        fare = abs(fare)
        log.append((rid, "Fixed negative fare_inr to absolute value"))
    d["fare_inr"] = round(fare, 2)

    if d["driver_rating"] is not None:
        rt = float(d["driver_rating"])
        if rt > 5.0 or rt < 1.0:
            d["driver_rating"] = 5.0 if rt > 5.0 else 1.0
            log.append((rid, f"Clamped out-of-range driver_rating {rt} -> {d['driver_rating']}"))

    cleaned.append(d)

with open("rides_clean.json", "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2)

print(f"Raw count: {len(raw_rides)} | Clean count: {len(cleaned)} | Removed/Quarantined: {len(raw_rides) - len(cleaned)}")
for entry in log:
    print(" -", entry)
