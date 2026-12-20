# Part 1: one print call, using sep

print(192, 168, 0, 1, sep=".")

print()

# Part 2: several print calls on the same line, using end

print(192, end=".")
print(168, end=".")
print(0, end=".")
print(1)
print("Ping", end=" ")
print("to", end=" ")
print("R1")