u = float(input(" enter initial velocity in m/s "))
v = float(input(" enter final velocity in m/s "))
a = float(input(" enter acceleration in m/s2 "))
d = v ** 2 - u ** 2 / 2 * a
print(f" displacement is {d}  meter ")  # here F-strings, or formatted string literals, allow you to embed expressions inside string literals using curly braces {}.