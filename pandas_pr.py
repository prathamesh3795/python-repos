import pandas as pd

# Create student data
data = {
    "Name": ["Rahul", "Amit", "Priya", "Sneha"],
    "Python": [80, 75, 90, 65],
    "ADBMS": [85, 70, 95, 60],
    "DSA": [75, 80, 85, 70]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate total marks
df["Total"] = df["Python"] + df["ADBMS"] + df["DSA"]

# Calculate average marks
df["Average"] = df["Total"] / 3

# Display result
df["Result"] = df["Average"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

# Display DataFrame

display(df)