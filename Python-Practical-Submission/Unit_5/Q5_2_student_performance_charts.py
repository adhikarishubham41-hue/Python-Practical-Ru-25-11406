# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 5 | Question: 5.2
"""Student marks analysis with bar, pie and histogram charts."""

import pandas as pd
import matplotlib.pyplot as plt

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

def main():
    data = {
        "Name": [f"Student{i:02d}" for i in range(1, 26)],
        "Python": [88,76,92,67,81,73,95,59,84,78,90,69,72,86,64,91,75,83,70,97,62,80,89,68,77],
        "Math":   [79,82,94,61,75,70,91,58,88,73,86,65,77,90,60,93,72,84,68,96,63,81,87,66,74],
        "DSA":    [85,71,96,64,78,75,92,55,82,80,89,62,74,88,67,94,70,86,72,98,59,83,91,65,76],
        "DBMS":   [90,74,89,68,83,77,94,60,86,79,92,66,75,87,63,95,73,82,71,99,61,85,88,69,78],
        "Statistics": [82,78,91,70,80,72,93,57,85,76,88,64,79,89,65,92,74,84,73,97,60,82,90,67,75],
    }
    df = pd.DataFrame(data)
    subjects = ["Python","Math","DSA","DBMS","Statistics"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade)
    averages = df[subjects].mean()
    print("Subject averages:\n", averages)
    print("\nStudent results:\n", df.to_string(index=False))
    print("\nGrade counts:\n", df["Grade"].value_counts())

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(subjects, averages, label="Average marks")
    ax.set(title="Average Marks by Subject", ylabel="Average mark", ylim=(0, 100))
    ax.grid(axis="y", alpha=0.3); ax.legend()
    for bar in bars: ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+1, f"{bar.get_height():.1f}", ha="center")
    fig.tight_layout(); fig.savefig("subject_average_bar.png", dpi=300); plt.close(fig)

    counts = df["Grade"].value_counts().reindex(["A","B","C","D","F"], fill_value=0)
    fig, ax = plt.subplots(figsize=(8, 7))
    top_index = counts.values.argmax()
    explode = [0.10 if i == top_index else 0 for i in range(len(counts))]
    ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, startangle=90)
    ax.set_title("Student Grade Distribution")
    ax.legend(counts.index, title="Grades")
    fig.tight_layout(); fig.savefig("grade_distribution_pie.png", dpi=300); plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of students")
    ax.grid(axis="y", alpha=0.3); ax.legend()
    fig.tight_layout(); fig.savefig("percentage_histogram.png", dpi=300); plt.close(fig)
    df.to_csv("student_performance.csv", index=False)
    print("Saved three high-resolution PNG charts and student_performance.csv.")

if __name__ == "__main__":
    main()
