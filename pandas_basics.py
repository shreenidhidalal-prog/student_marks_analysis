import pandas as pd

# Create student data
data = {
    "Name": ["shreenidhi", "raksha", "reshma", "anku"],
    "Age": [20, 19, 21, 20],
    "Marks": [85, 90, 78, 95]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display data
print("Student Details:")
print(df)

# Calculate average marks
print("\nAverage Marks:")
print(df["Marks"].mean())

# Find highest marks
print("\nHighest Marks:")
print(df["Marks"].max())