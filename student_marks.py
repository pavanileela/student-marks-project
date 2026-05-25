def check_result(mark):
    if mark >= 30:
        return "Pass"
    else:
        return "Fail"

subjects = {
    "Maths": 80,
    "Science": 25,
    "English": 60,
    "Social": 45,
    "Computer": 20
}

print("===== Student Marks Report =====")

for subject, mark in subjects.items():
    result = check_result(mark)

    print(f"Subject: {subject}")
    print(f"Marks: {mark}")
    print(f"Result: {result}")
    print("---------------------")