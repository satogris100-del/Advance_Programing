Scores = {
     "Siek" : [85, 90, 78, 40,12, 30],
     "Sok" : [76, 84, 18, 82, 30, 50],
     "Sokha" : [91, 87, 94, 44, 90, 20]
}

Name = [name for name in Scores.keys()]
total_scores = [sum(students_scores) for students_scores in Scores.values()]

fail_scores = [score for students_scores in Scores.values() for score in students_scores if score < 50]

average_scores = [f"{sum(students_scores) / len(students_scores):.2f}" for students_scores in Scores.values()]
grade = ["A" if avg >= 90 else "B" if avg >= 80 else "C" if avg >= 70 else "D" if avg >= 60 else "F" for avg in [sum(students_scores) / len(students_scores) for students_scores in Scores.values()]]


print(f"Student Names: {Name}: Scores: {Scores}")
print(f"Total Scores: {total_scores}")
print(f"Average Scores: {average_scores}")
print(f"Fail Scores: {fail_scores}")
print(f"Grades: {grade}")
