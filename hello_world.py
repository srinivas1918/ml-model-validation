# Setup
a = 7
b = 3

# Addition: a + b -> Sum of a and b
print("a + b =", a + b)  # a + b = 10

# Subtraction: a - b -> Difference of a and b
print("a - b =", a - b)  # a - b = 4

# Multiplication: a * b -> Product of a and b
print("a * b =", a * b)  # a * b = 21

# True division: a / b -> Quotient (float) of a and b
print("a / b =", a / b)  # a / b = 2.3333333333333335

# Floor division: a // b -> Quotient with fractional part removed (floor)
print("a // b =", a // b)  # a // b = 2

# Modulus: a % b -> Remainder after integer division
print("a % b =", a % b)  # a % b = 1

# Exponentiation: a ** b -> a raised to the power of b
print("a ** b =", a ** b)  # a ** b = 343

# Negation: -a -> The negative of a
print("-a =", -a)  # -a = -7

#### Least diff ###
# ...existing code...
print(sorted([-2, 3, -1, 4], key=abs))              # -> [-1, -2, 3, 4]

# Tie example (stability):
vals = [-2, 2, -1, 1]
print(sorted(vals, key=abs))                        # -> [-1, 1, -2, 2] (1-group then 2-group, original order inside groups)

# Break ties explicitly (abs then numeric value):
print(sorted(vals, key=lambda x: (abs(x), x)))      # -> [-1, 1, -2, 2] (same here)
print(sorted(vals, key=lambda x: (abs(x), -x)))     # -> [1, -1, 2, -2] (prefer larger sign when abs ties)
# ...existing code...
# ...existing code...
print(sorted([-2, 3, -1, 4], key=abs))              # -> [-1, -2, 3, 4]

# Tie example (stability):
vals = [-2, 2, -1, 1]
print(sorted(vals, key=abs))                        # -> [-1, 1, -2, 2] (1-group then 2-group, original order inside groups)

# Break ties explicitly (abs then numeric value):
print(sorted(vals, key=lambda x: (abs(x), x)))      # -> [-1, 1, -2, 2] (same here)
print(sorted(vals, key=lambda x: (abs(x), -x)))     # -> [1, -1, 2, -2] (prefer larger sign when abs ties)
# ...existing code...

#count negive numbers also print unique negtive numbers

neg_count = sum(1 for x in vals if x < 0)
print("Count of negative numbers:", neg_count)  # Count of negative numbers: 2

unique_negatives = [x for x in dict.fromkeys(vals) if x < 0]  # preserves original order
print("Unique negative numbers (original order):", unique_negatives)
#count negive numbers also print unique negtive numbers


claim = "Pluto is a planet!"

unique_words = list(dict.fromkeys(claim.split()))
print("Unique words in claim:", unique_words)