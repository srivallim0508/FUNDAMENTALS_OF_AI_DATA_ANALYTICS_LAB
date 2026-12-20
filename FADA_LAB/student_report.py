import csv
import json
import requests
def read_students(filename):
    students = []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            student = {
                "id": row["id"],
               "name": row["name"],
                "marks": [
                    int(row["math"]),
                    int(row["science"]),
                    int(row["english"])
                ]
            }
            students.append(student)
    return students
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
def fetch_api_data(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()
def read_sample_json(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)
def process_students(students, supplementary):
    results = []
    extra_by_id = {
        str(item["id"]): item for item in supplementary
    }

    for student in students:
        total = sum(student["marks"])
        average = round(total / len(student["marks"]), 2)
        grade = calculate_grade(average)
        extra = extra_by_id.get(student["id"], {})

        result = {
            "id": student["id"],
            "name": student["name"],
            "marks": student["marks"],
            "total": total,
            "average": average,
            "grade": grade,
            "club": extra.get("club", "Not available")
        }
        results.append(result)

    return results
def save_results(results, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)
def main():
    students = read_students("students.csv")
    supplementary = read_sample_json("supplementary.json")
    results = process_students(students, supplementary)
    save_results(results, "student_results.json")

    print("Student results saved to student_results.json")
    for student in results:
        print(
            f"{student['name']} | Total: {student['total']} | "
            f"Average: {student['average']} | Grade: {student['grade']}"
        )
if __name__ == "__main__":
    main() 
