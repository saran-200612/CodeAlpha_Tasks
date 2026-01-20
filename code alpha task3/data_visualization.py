# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("student_data.csv")

# Set seaborn style
sns.set(style="whitegrid")

# 1️⃣ Bar Chart – Marks by Student
plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Marks"], color="skyblue")
plt.title("Marks of Students")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.show()

# 2️⃣ Pie Chart – Gender Distribution
gender_counts = df["Gender"].value_counts()
plt.figure(figsize=(6,6))
plt.pie(gender_counts, labels=gender_counts.index, autopct="%1.1f%%", startangle=90)
plt.title("Gender Distribution")
plt.show()

# 3️⃣ Line Chart – Marks Trend
plt.figure(figsize=(8,5))
plt.plot(df["Name"], df["Marks"], marker="o")
plt.title("Marks Trend")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.show()

# 4️⃣ Scatter Plot – Age vs Marks
plt.figure(figsize=(6,4))
sns.scatterplot(x="Age", y="Marks", data=df)
plt.title("Age vs Marks")
plt.show()
