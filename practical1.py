import csv
import json
import requests

def grade(total):
    avg = total / 3
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"

students = []

with open("students.csv", "r") as file:
    data = csv.DictReader(file)

    for row in data:
        total = (int(row["maths"]) +
                 int(row["science"]) +
                 int(row["english"]))

        student = {
            "name": row["name"],
            "total": total,
            "grade": grade(total)
        }
        students.append(student)

response = requests.get(
    "https://jsonplaceholder.typicode.com/users",
    timeout=10
)
response.raise_for_status()
api_data = response.json()

result = {
    "students": students,
    "api_data": api_data
}

with open("result.json", "w") as file:
    json.dump(result, file, indent=4)

print("Data saved successfully!")
print(students)