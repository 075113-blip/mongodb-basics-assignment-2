// Assignment 2: Two Business Problems Analysed with MongoDB Queries & Aggregation Pipelines
// Database: mobility_db | Collection: rides
// Usage:
//   mongoimport --db mobility_db --collection rides --file rides_clean.json --jsonArray --drop
//   mongosh < mongodb_analysis.js > analysis_outputs.txt

use("mobility_db");

print("=== 0. RECONCILIATION CHECKS ===");
print("Total clean documents:", db.rides.countDocuments());
db.rides.aggregate([
  { $group: { _id: "$status", count: { $sum: 1 }, revenue_inr: { $sum: "$fare_inr" } } },
  { $sort: { count: -1 } }
]).forEach(printjson);

print("\n=== PROBLEM 1: Cancellation Rate by Pickup Zone (min_rides >= 20) ===");
// Stage order:
// 1. $group: compute total bookings, cancelled bookings (Rider + Driver), and No Driver Found per pickup_zone
// 2. $match: apply minimum volume threshold (total_rides >= 20) to avoid unstable small-sample rates
// 3. $project: compute cancellation_rate_pct = (cancelled_rides / total_rides) * 100
// 4. $sort: rank highest cancellation rate first
db.rides.aggregate([
  {
    $group: {
      _id: "$pickup_zone",
      total_rides: { $sum: 1 },
      completed_rides: { $sum: { $cond: [{ $eq: ["$status", "Completed"] }, 1, 0] } },
      cancelled_rides: {
        $sum: {
          $cond: [
            { $in: ["$status", ["Cancelled by Rider", "Cancelled by Driver"]] },
            1,
            0
          ]
        }
      },
      no_driver_found: { $sum: { $cond: [{ $eq: ["$status", "No Driver Found"] }, 1, 0] } },
      total_revenue_inr: { $sum: "$fare_inr" }
    }
  },
  { $match: { total_rides: { $gte: 20 } } },
  {
    $project: {
      _id: 0,
      pickup_zone: "$_id",
      total_rides: 1,
      completed_rides: 1,
      cancelled_rides: 1,
      no_driver_found: 1,
      cancellation_rate_pct: {
        $round: [{ $multiply: [{ $divide: ["$cancelled_rides", "$total_rides"] }, 100] }, 2]
      },
      total_revenue_inr: { $round: ["$total_revenue_inr", 2] }
    }
  },
  { $sort: { cancellation_rate_pct: -1 } }
]).forEach(printjson);

print("\n=== PROBLEM 2: Completed Ride Revenue & Unit Economics by Vehicle Type ===");
// Stage order:
// 1. $match: restrict population strictly to Completed rides (fare_inr > 0)
// 2. $group: sum revenue, distance, ride count, and average driver_rating per vehicle_type
// 3. $project: calculate avg_fare_inr (revenue/rides) and rev_per_km (revenue/distance)
// 4. $sort: rank highest total revenue first
db.rides.aggregate([
  { $match: { status: "Completed" } },
  {
    $group: {
      _id: "$vehicle_type",
      completed_rides: { $sum: 1 },
      total_revenue_inr: { $sum: "$fare_inr" },
      total_distance_km: { $sum: "$distance_km" },
      avg_driver_rating: { $avg: "$driver_rating" }
    }
  },
  {
    $project: {
      _id: 0,
      vehicle_type: "$_id",
      completed_rides: 1,
      total_revenue_inr: { $round: ["$total_revenue_inr", 2] },
      avg_fare_inr: { $round: [{ $divide: ["$total_revenue_inr", "$completed_rides"] }, 2] },
      rev_per_km_inr: { $round: [{ $divide: ["$total_revenue_inr", "$total_distance_km"] }, 2] },
      avg_driver_rating: { $round: ["$avg_driver_rating", 2] }
    }
  },
  { $sort: { total_revenue_inr: -1 } }
]).forEach(printjson);
