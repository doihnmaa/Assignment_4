#alisa shyshkina
def get_successful_students(students_list, passing_score=60):
    successful_students = {}
    for student in students_list:
        name = student["name"]
        scores = student["scores"]
        if all(score >= passing_score for score in scores.values()):
            avg_score = sum(scores.values()) / len(scores)
            successful_students[name] = avg_score
    return successful_students

students_math_results = [
{"name": "Олександр", "scores": {"Calculus": 85, "Algebra": 90, "Discrete Math": 78}},
{"name": "Марія", "scores": {"Calculus": 65, "Algebra": 55, "Discrete Math": 70}},
{"name": "Іван", "scores": {"Calculus": 92, "Algebra": 88,"Discrete Math": 95}},
{"name": "Анна", "scores": {"Calculus": 45, "Algebra": 60,"Discrete Math": 50}}]
result = get_successful_students(students_math_results)
print("Успішні студенти:")
for name, avg in result.items():
    print(f"{name}. середній бал = {avg:.2f}")