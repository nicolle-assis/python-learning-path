# Step # Version 1: swap with a temporary variable
vlan_a = 10
vlan_b = 20

print("Before:", "vlan_a =", vlan_a, "vlan_b =", vlan_b)

vlan_temp = vlan_a
vlan_a = vlan_b
vlan_b = vlan_temp

print("After:", "vlan_b =", vlan_b, "vlan_a =", vlan_a)

# Version 2: swap without a temporary variable
print("-" * 5)

vlan_a, vlan_b = 10, 20
print("Before:", "vlan_a =", vlan_a, "vlan_b =", vlan_b)

vlan_b, vlan_a = vlan_a, vlan_b
print("After:", "vlan_b = ", vlan_b, "vlan_a = ", vlan_a)
