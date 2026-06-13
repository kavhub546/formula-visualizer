import pandas as pd

data = []

# Linear
for m in range(1, 51):
    for b in range(-20, 21):
        data.append([f"y={m}x+{b}", "Linear"])

# Quadratic
for a in range(1, 21):
    for b in range(-20, 21):
        for c in range(-20, 21):
            data.append([f"{a}x^2+{b}x+{c}=0", "Quadratic"])

# Polynomial
for a in range(1, 21):
    data.append([f"{a}x^3+2x^2+x", "Polynomial"])
    data.append([f"{a}x^4+x^2+1", "Polynomial"])

# Identities
identities = [
    "(a+b)^2",
    "(a-b)^2",
    "a^2-b^2",
    "(a+b)^3",
    "(a-b)^3"
]

for expr in identities:
    data.append([expr, "Identity"])

# Functions
for a in range(1, 51):
    data.append([f"f(x)={a}x+5", "Function"])
    data.append([f"f(x)=x^2+{a}x+2", "Function"])

df = pd.DataFrame(data, columns=["formula", "label"])

df.to_csv("data/algebra_dataset.csv", index=False)

print(f"Generated {len(df)} samples")