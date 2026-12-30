import json
data = [
    {"name": "Sara", "marks": [80, 90, 85]},
    {"name": "Ali", "marks": [60, 70, 65]},
    {"name": "Ahmed", "marks": [40, 45, 35]},
]

with open("students.json", "w") as f:
    json.dump(data, f, indent=2)

def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        return average(self.marks)
try:
    with open("students.json") as f:
        records = json.load(f)
except FileNotFoundError:
    print("students.json was not found")
    records = []
results = []
for record in records:
    student = Student(record["name"], record["marks"])
    avg = student.result()

    if avg >= 50:
        status = "Pass"
    else:
        status = "Fail"

    print(student.name, avg, status)
    results.append({"name": student.name, "average": avg, "status": status})
    results.append({"name": student.name, "average": avg})

with open("results.json", "w") as f:
    json.dump(results, f, indent=2)