has_student_id = True
score = 75
if has_student_id:
     if score >= 50:
          print("Certificate approved.")
     else:
          print("Student did not pass.")
else:
     print("Student ID is required.")