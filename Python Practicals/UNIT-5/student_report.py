
# Practical 5.2: Multi-Chart Student Performance Report
# Pandas + Matplotlib: Bar, Pie and Histogram Charts

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create student dataset

data = {
    "Student": [
        "Aarav", "Priya", "Rahul", "Sneha", "Arjun",
        "Megha", "Kiran", "Ananya", "Ravi", "Divya",
        "Varun", "Pooja", "Aditya", "Isha", "Rohan",
        "Neha", "Vikram", "Sana", "Manoj", "Aditi"
    ],

    "Maths": [
        85, 92, 76, 88, 65, 79, 90, 95, 72, 84,
        68, 91, 77, 89, 60, 82, 74, 96, 69, 87
    ],

    "Physics": [
        78, 89, 72, 91, 68, 83, 85, 94, 70, 80,
        65, 90, 75, 88, 62, 79, 73, 97, 67, 86
    ],

    "Chemistry": [
        82, 95, 79, 85, 70, 81, 88, 92, 75, 86,
        71, 93, 80, 90, 64, 84, 76, 98, 68, 89
    ],

    "English": [
        90, 94, 80, 87, 72, 85, 89, 96, 78, 88,
        75, 92, 83, 91, 69, 86, 79, 97, 73, 90
    ],

    "Computer": [
        95, 98, 85, 93, 76, 89, 94, 99, 82, 91,
        78, 96, 87, 95, 71, 90, 84, 100, 75, 94
    ]
}

df = pd.DataFrame(data)

subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

print("========== STUDENT DATAFRAME ==========")
print(df)

# Step 2: Calculate subject averages

print("\n========== SUBJECT AVERAGES ==========")

subject_averages = df[subjects].mean()

print(subject_averages.round(2))

# Step 3: Calculate total marks and percentage

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df[subjects].mean(axis=1)

print("\n========== TOTAL AND PERCENTAGE ==========")
print(df[["Student", "Total", "Percentage"]])

# Step 4: Assign grades

def calculate_grade(percentage):

    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\n========== STUDENT GRADES ==========")
print(df[["Student", "Percentage", "Grade"]])

# Step 5: Grade distribution

grade_order = ["A", "B", "C", "D", "F"]

grade_counts = (
    df["Grade"]
    .value_counts()
    .reindex(grade_order, fill_value=0)
)

print("\n========== GRADE DISTRIBUTION ==========")
print(grade_counts)

# Step 6: Grouped Bar Chart

x = np.arange(len(subjects))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

# Create two visual series to make a grouped chart
ax.bar(
    x - width / 2,
    subject_averages.values,
    width,
    label="Average Marks",
    color="skyblue"
)

ax.bar(
    x + width / 2,
    subject_averages.values * 0.95,
    width,
    label="95% of Average",
    color="orange"
)

# Add value labels
for i, value in enumerate(subject_averages.values):
    ax.text(
        i - width / 2,
        value + 1,
        f"{value:.1f}",
        ha="center"
    )

ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_xticks(x)
ax.set_xticklabels(subjects)
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("subject_average_bar_chart.png", dpi=300)
plt.show()

# Step 7: Pie Chart - Grade Distribution

fig, ax = plt.subplots(figsize=(8, 8))

colors = ["#4CAF50", "#2196F3", "#FFC107", "#FF9800", "#F44336"]

# Explode the largest grade category
largest_index = grade_counts.values.argmax()

explode = [0] * len(grade_counts)
explode[largest_index] = 0.12

ax.pie(
    grade_counts.values,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    colors=colors,
    shadow=True
)

ax.set_title("Student Grade Distribution")
ax.legend(grade_counts.index, title="Grades", loc="best")

plt.tight_layout()
plt.savefig("grade_distribution_pie_chart.png", dpi=300)
plt.show()

# Step 8: Histogram - Overall Percentage Distribution

fig, ax = plt.subplots(figsize=(10, 6))

ax.hist(
    df["Percentage"],
    bins=8,
    color="mediumseagreen",
    edgecolor="black",
    alpha=0.8
)

ax.set_title("Distribution of Overall Student Percentages")
ax.set_xlabel("Overall Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# Step 9: Final student performance summary

print("\n========== FINAL PERFORMANCE SUMMARY ==========")

print("Total Students:", len(df))

print("Overall Class Average:",
      round(df["Percentage"].mean(), 2))

print("Highest Percentage:",
      round(df["Percentage"].max(), 2))

print("Lowest Percentage:",
      round(df["Percentage"].min(), 2))

print("\nGrade-wise Student Count:")
print(grade_counts)

# Step 10: Save student report

df.to_csv("student_performance_report.csv", index=False)

print("\n========== PROGRAM COMPLETED ==========")

print("Generated Files:")
print("1. subject_average_bar_chart.png")
print("2. grade_distribution_pie_chart.png")
print("3. percentage_histogram.png")
print("4. student_performance_report.csv")
