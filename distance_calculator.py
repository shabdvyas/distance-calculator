#!/usr/bin/env python3
"""Distance Calculator - great-circle distance between cities or coordinates.

Uses the haversine formula (stdlib only, offline). Includes coordinates
for 24 major world cities.
"""
import argparse
import math

CITIES = {
    "delhi": (28.6139, 77.2090), "mumbai": (19.0760, 72.8777),
    "jaipur": (26.9124, 75.7873), "bengaluru": (12.9716, 77.5946),
    "kolkata": (22.5726, 88.3639), "chennai": (13.0827, 80.2707),
    "london": (51.5074, -0.1278), "paris": (48.8566, 2.3522),
    "new york": (40.7128, -74.0060), "tokyo": (35.6762, 139.6503),
    "sydney": (-33.8688, 151.2093), "dubai": (25.2048, 55.2708),
    "singapore": (1.3521, 103.8198), "bangkok": (13.7563, 100.5018),
    "berlin": (52.5200, 13.4050), "rome": (41.9028, 12.4964),
    "moscow": (55.7558, 37.6173), "cairo": (30.0444, 31.2357),
    "toronto": (43.6532, -79.3832), "los angeles": (34.0522, -118.2437),
    "beijing": (39.9042, 116.4074), "rio de janeiro": (-22.9068, -43.1729),
    "cape town": (-33.9249, 18.4241), "melbourne": (-37.8136, 144.9631),
}

def haversine(lat1, lon1, lat2, lon2):
    """Return great-circle distance in km between two lat/lon points."""
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlmb = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlmb / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))

def city_coords(name):
    key = name.strip().lower()
    if key not in CITIES:
        raise ValueError(f"Unknown city: {name!r}. Try --list to see supported cities.")
    return CITIES[key]

def describe(km):
    miles = km * 0.621371
    hours = km / 900.0  # typical cruising speed
    return f"{km:,.0f} km ({miles:,.0f} miles)  |  ~{hours:.1f} h by air at 900 km/h"

def main():
    p = argparse.ArgumentParser(description="Distance Calculator - haversine distance between places.")
    p.add_argument("--from", dest="frm", help="Origin city name")
    p.add_argument("--to", dest="to", help="Destination city name")
    p.add_argument("--coords", nargs=4, type=float, metavar=("LAT1", "LON1", "LAT2", "LON2"),
                   help="Distance between two raw coordinates")
    p.add_argument("--list", action="store_true", help="List supported cities")
    args = p.parse_args()
    if args.list:
        print("Supported cities:")
        for c in sorted(CITIES):
            print(f"  - {c.title()}: {CITIES[c][0]}, {CITIES[c][1]}")
        return
    if args.coords:
        lat1, lon1, lat2, lon2 = args.coords
        print(f"Distance: {describe(haversine(lat1, lon1, lat2, lon2))}")
        return
    if args.frm and args.to:
        lat1, lon1 = city_coords(args.frm)
        lat2, lon2 = city_coords(args.to)
        print(f"{args.frm.title()} -> {args.to.title()}: {describe(haversine(lat1, lon1, lat2, lon2))}")
        return
    # Demo mode (no arguments): two worked examples.
    print("Distance Calculator - demo")
    for a, b in [("Delhi", "London"), ("Delhi", "Mumbai"), ("Paris", "Tokyo")]:
        lat1, lon1 = city_coords(a); lat2, lon2 = city_coords(b)
        print(f"{a} -> {b}: {describe(haversine(lat1, lon1, lat2, lon2))}")
    print("\nTry: python3 distance_calculator.py --from Delhi --to London")
    print("     python3 distance_calculator.py --list")

if __name__ == "__main__":
    main()
