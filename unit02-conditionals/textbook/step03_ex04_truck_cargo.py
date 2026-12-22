import sys

origin_state_code = int(input("Origin state code: "))
load_weight = float(input("Load weight (t): "))
cargo_code = int(input("Cargo code: "))

weight_in_kg = load_weight * 1000

if 10 <= cargo_code <= 20:
    cargo_price = weight_in_kg * 180
elif 21 <= cargo_code <= 30:
    cargo_price = weight_in_kg * 120
elif 31 <= cargo_code <= 40:
    cargo_price = weight_in_kg * 230
else:
    print("Invalid cargo code")
    sys.exit()

if origin_state_code == 1:
    tax = cargo_price * 0.20
elif origin_state_code == 2:
    tax = cargo_price * 0.15
elif origin_state_code == 3:
    tax = cargo_price * 0.10
elif origin_state_code == 4:
    tax = cargo_price * 0.05
else:
    print("Invalid origin state code")
    sys.exit()

total_cargo_value = cargo_price + tax

print("=" * 50)

print("Weight of the load in kilograms:", round(weight_in_kg, 2), "Kg")
print("Cargo price: R$", round(cargo_price, 2))
print("Tax amount: R$", round(tax, 2))
print("Total value of the shipment: R$", round(total_cargo_value, 2))