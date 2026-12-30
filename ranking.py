students = [
    {"name": "Sara", "mark": 85},
    {"name": "Ali", "mark": 65},
    {"name": "Ahmed", "mark": 40},
    {"name": "Hina", "mark": 92},
    {"name": "Usman", "mark": 55},
    {"name": "Mohammad", "mark": 75},
]

fail = [s for s in students if s["mark"] < 50]
passed = [s for s in students if s["mark"] >= 50]

print("Failed:")
for s in fail:
    print(f"{s['name']}: {s['mark']}")

print("Passed:")
for s in sorted(passed, key=lambda s: s["mark"]):
    print(f"{s['name']}: {s['mark']}")
print("Total failed:", len(fail))
print("Total passed:", len(passed))
print("Highest mark:", max(s["mark"] for s in students))
