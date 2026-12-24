Scores =[
     [85, 90, 78, 40,12, 30],
     [76, 84, 18, 82, 30, 50],
     [91, 87, 94, 44, 90, 20]
]

sum_scores = [sum(students_scores) for students_scores in Scores]

fail_scores = [score for students_scores in Scores for score in students_scores if score < 50]
average_scores = [f"{sum(students_scores) / len(students_scores):.2f}" for students_scores in Scores]

     

print(f"Total Scores: {sum_scores}")
print(f"Average Scores: {average_scores}")
print(f"Fail Scores: {fail_scores}")