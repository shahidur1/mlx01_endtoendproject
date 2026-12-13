import numpy as np
import pandas as pd

# Set seed for reproducible results
np.random.seed(42)

# Generate 100 dummy student records
n_samples = 100
cgpa = np.round(np.random.uniform(5.0, 9.8, n_samples), 2)
iq = np.random.randint(80, 145, n_samples)

# Create placement logic (1 = Yes, 0 = No) with slight randomness
score = (cgpa * 10) + (iq * 0.3) + np.random.normal(0, 5, n_samples)
placement = (score > 105).astype(int)

# Save to placement.csv
df = pd.DataFrame({
    "cgpa": cgpa,
    "iq": iq,
    "placement": placement
})

df.to_csv("placement.csv", index=False)
print("Created placement.csv with 100 rows!")
print(df.head())
