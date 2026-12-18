# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 1 | Question: 1.3
"""Immutable nested-tuple student gradebook analytics."""

def grade(percentage):
    if percentage >= 90: return "A"
    if percentage >= 75: return "B"
    if percentage >= 60: return "C"
    if percentage >= 40: return "D"
    return "F"

def main():
    n = int(input("Number of students: "))
    if n <= 0:
        raise ValueError("At least one student is required.")
    records = []
    for _ in range(n):
        roll = input("Roll number: ").strip()
        name = input("Name: ").strip()
        marks = tuple(float(input(f"Marks in subject {i+1} (0-100): ")) for i in range(4))
        if any(m < 0 or m > 100 for m in marks):
            raise ValueError("Marks must be between 0 and 100.")
        records.append((roll, name, marks))
    students = tuple(records)

    results = []
    subject_totals = [0.0] * 4
    passing_all = 0
    for roll, name, marks in students:
        total = sum(marks)
        percentage = total / 4
        results.append((name, total, percentage, grade(percentage)))
        subject_totals = [a + b for a, b in zip(subject_totals, marks)]
        passing_all += all(m >= 40 for m in marks)

    ranked = tuple(item[0] for item in sorted(results, key=lambda x: x[2], reverse=True))
    topper = max(results, key=lambda x: x[2])
    lowest = min(results, key=lambda x: x[2])
    print("\nNAME                 TOTAL   PERCENT   GRADE")
    for name, total, pct, letter in results:
        print(f"{name:<20} {total:>5.1f}   {pct:>6.2f}%   {letter}")
    print("Class topper:", topper)
    print("Lowest scorer:", lowest)
    print("Subject averages:", tuple(round(x / n, 2) for x in subject_totals))
    print("Passing all subjects:", passing_all)
    print("Ranked names:", ranked)

if __name__ == "__main__":
    main()
