# Integer: no decimal part
print(42, type(42), sep=" = ")

# Float: the decimal point makes it a float
print(3.14, type(3.14), sep=" = ")

# String: digits inside quotes are text
print('"42"', type("42"), sep=" = ")

# Boolean: only True or False 
print(True, type(True), sep=" = ")

# Hexadecimal literal: still an int, printed in decimal
print(0xFF, "(0xFF)", type(0xFF), sep=" = ")

#  Binary literal: still an int, printed in decimal 
print(0b11000000, "(0b11000000)", type(0b11000000), sep=" = ")

# Scientific notation: always a float
print(1e3, "(1e3)", type(1e3), sep=" = ")
