# ============================================================
# Problem 9: Electricity Bill with Progressive Tiers
# ============================================================
print("\n--- Problem 9 ---")

def electricity_bill(kwh):
    if kwh < 0:
        return None
    tier1 = min(kwh, 50)
    tier2 = min(max(kwh - 50, 0), 150)
    tier3 = max(kwh - 200, 0)
    subtotal = tier1 * 480 + tier2 * 610 + tier3 * 730 + 2000
    return round(subtotal * 1.10)

for usage in (0, 35, 50, 120, 200, 350):
    bill = electricity_bill(usage)
    usd = bill / 4100
    print(f"{usage:4d} kWh -> {bill:9,} riel  (≈ {usd:6.2f} USD)")

user_input = input("Enter monthly consumption (kWh): ")
try:
    user_kwh = float(user_input)
    user_bill = electricity_bill(user_kwh)
    if user_bill is None:
        print("Consumption cannot be negative.")
    else:
        print(f"Your bill: {user_bill:,} riel (≈ {user_bill / 4100:.2f} USD)")
except ValueError:
    print("Invalid number.")