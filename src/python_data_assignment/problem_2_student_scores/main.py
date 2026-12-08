
import requests
import csv
import matplotlib.pyplot as plt
from io import StringIO

# URL of student performance dataset
url = "https://raw.githubusercontent.com/shfarhaan/Students-Performance-in-Exams/main/StudentsPerformance100.csv"

try:
    # Download dataset
    response = requests.get(url, timeout=20)
    response.raise_for_status()

    print("Student data fetched successfully!")

    # Read CSV data
    data = csv.DictReader(StringIO(response.text))

    names = []
    scores = []

    # Get math scores of students
    for i, row in enumerate(data):
        if i == 10:
            break
        names.append("Student " + str(i + 1))
        scores.append(int(row["math score"]))

    # Calculate average score
    average = sum(scores) / len(scores)

    print("\nMath Scores:")

    for i in range(len(scores)):
        print(names[i], ":", scores[i])

    print("\nTotal Students:", len(scores))
    print("Average Math Score:", round(average, 2))

    # Create bar chart
    plt.figure(figsize=(12, 6))

    plt.bar(names, scores, label="Math Scores")
    plt.axhline(
        y=average,
        color="red",
        linestyle="--",
        label="Average Score"
    )

    plt.xlabel("Students")
    plt.ylabel("Math Marks")
    plt.title("Student Math Performance Analysis")
    plt.xticks(rotation=90)
    plt.legend()
    plt.tight_layout()

    # Save chart
    plt.savefig(
        "src/python_data_assignment/problem_2_student_scores/student_scores.png"
    )

    print("\nChart saved successfully!")

    # Display chart
    plt.show()

except requests.exceptions.RequestException as e:
    print("Error downloading dataset:", e)

except (ValueError, KeyError, ZeroDivisionError) as e:
    print("Error processing dataset:", e)
