import mpmath

# Set precision to 13690 digits (1 extra for rounding safety)
mpmath.mp.dps = 13690

pi_str = str(mpmath.pi)
pi_digits = pi_str[:13690]

# Save to a text file
with open("pi_13689_digits.txt", "w") as f:
    f.write(pi_digits)

print("Saved first 13689 digits of π to pi_13689_digits.txt")