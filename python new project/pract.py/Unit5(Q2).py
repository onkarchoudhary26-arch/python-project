#Multi-Chart Student Performance Report
#Pandas + Matplotlib: Bar, Pie & Histogram Charts

import pandas as pd
import matplotlib.pyplot as plt

# 1. Create DataFrame of 20 students
data = {
    "Name": [
        "Rahul", "Priya", "Aman", "Neha", "Rohit",
        "Simran", "Karan", "Pooja", "Ankit", "Sneha",
        "Arjun", "Riya", "Vikas", "Meena", "Sahil",
        "Tina", "Mohit", "Kavya", "Deepak", "Anjali"
    ],
    "Maths": [85, 92, 45, 78, 35, 88, 55, 95, 30, 82,
              75, 90, 60, 70, 40, 85, 65, 93, 50, 80],
    "Science": [80, 90, 50, 75, 40, 85, 60, 92, 35, 80,
                78, 88, 65, 72, 45, 82, 68, 90, 55, 85],
    "English": [75, 88, 55, 80, 45, 90, 65, 95, 40, 85,
                80, 92, 70, 75, 50, 88, 72, 94, 60, 82],
    "Python": [90, 95, 60, 85, 50, 92, 70, 98, 45, 88,
               85, 94, 75, 80, 55, 90, 78, 96, 65, 87],
    "Java": [85, 90, 55, 82, 40, 88, 65, 95, 35, 85,
             80, 92, 70, 78, 50, 87, 75, 93, 60, 84]
}

df = pd.DataFrame(data)

subjects = ["Maths", "Science", "English", "Python", "Java"]

# 2. Total and Percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# 3. Grade Calculation
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("===== STUDENT PERFORMANCE REPORT =====")
print(df)

# 4. Subject Averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

# 5. Bar Chart
plt.figure(figsize=(9, 5))

bars = plt.bar(
    subjects,
    averages,
    color=["blue", "green", "orange", "purple", "red"],
    label="Average Marks"
)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 1,
        f"{bar.get_height():.1f}",
        ha="center"
    )

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# 6. Pie Chart
grade_count = df["Grade"].value_counts()

explode = [0.1] + [0] * (len(grade_count) - 1)

plt.figure(figsize=(7, 7))

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# 7. Histogram
plt.figure(figsize=(9, 5))

plt.hist(
    df["Percentage"],
    bins=8,
    color="skyblue",
    edgecolor="black",
    label="Students"
)

plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll Charts Saved Successfully!")