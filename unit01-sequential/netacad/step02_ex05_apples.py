john_apples = 3
mary_apples = 5
adam_apples = 6
total_people = 3  # number of people

print(john_apples, mary_apples, adam_apples, sep=", ")

total_apples = john_apples + mary_apples + adam_apples  # total of apples
print("Total apples:", total_apples)

apples_per_person = total_apples // total_people  # whole apples for each
print("Apples per person:", apples_per_person)

# Experiment: joining text and a number with +
# leftover_apples = total_apples % total_people
# print("Leftover apples: " + leftover_apples)
# TypeError: can only concatenate str (not "int") to str
# The + only joins two texts (or adds two numbers).
# Fix 1: use a comma. Fix 2: convert the number with str().

leftover_apples = total_apples % total_people  # apples left after dividing
print("Leftover apples:", leftover_apples)
print("Leftover apples: " + str(leftover_apples))