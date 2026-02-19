import pandas as pd

data = {
    "RollNo": [101, 102, 103, 104, 105],
    "Name": ["Arun", "Bhavya", "Charan", "Divya", "Esha"],
    "Maths": [85, 78, 92, 74, 88],
    "Science": [90, 82, 89, 76, 91],
    "English": [88, 80, 84, 79, 87]
}

df = pd.DataFrame(data)

print("Student DataFrame:\n")
print(df)

print("\nSummary Statistics:\n")
print(df.describe())
