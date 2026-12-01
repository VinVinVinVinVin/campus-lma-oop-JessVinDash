
from student import StudentProfile
from portal import CoursePortal
from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader


# 1. Create student profile and course portal
student = StudentProfile("Jesse", "2026-001", 100)
portal = CoursePortal("Introduction to Programming")

print("=== CAMPUS LMS ===")

# 2. Test submission before the deadline
portal.accept_submission(student.name)

# 3. Create two quizzes
quiz1 = Quiz("Python Basics Quiz", 20, 10)
quiz2 = Quiz("Object-Oriented Programming Quiz", 20, 10)

# 4. Submit quiz answers
quiz1.submit_work(8)
quiz2.submit_work(9)

# 5. Create two essays
essay1 = Essay("Introduction to OOP Essay", 30, 500)
essay2 = Essay("Python Reflection Essay", 30, 500)

# 6. Submit essay word counts
essay1.submit_work(600)
essay2.submit_work(400)

# 7. Put all assignments into one mixed list
assignments = [quiz1, quiz2, essay1, essay2]

# 8. Process all assignments using the BatchGrader
grader = BatchGrader()
grader.process_grades(assignments, student)
