
import json
from models import Student, Course

FILE_NAME = "data.json"


# B. Create save_data()
def save_data(students, courses):
    data = {
        "students": [],
        "courses": []
    }

    for s in students:
        data["students"].append(s.to_dict())

    for c in courses:
        data["courses"].append(c.to_dict())

    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=2)


# C. Create load_data()
def load_data():
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)

    except FileNotFoundError:
        return [], []

    # D. Turn dictionaries back into objects
    students = []

    for d in data["students"]:
        students.append(
            Student(
                d["id"],
                d["name"],
                d["age"],
                d["courses"]
            )
        )

    courses = []

    for d in data["courses"]:
        courses.append(
            Course(
                d["id"],
                d["name"],
                d["students"]
            )
        )

    return students, courses
