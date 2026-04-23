# This program loads student data from a CSV file and creates a simple analysis report.
from models import DataAnalyzer

analyzer = DataAnalyzer()
analyzer.load_from_csv("students.csv")

print("STUDENT DATA REPORT")
print("-------------------")
print("Student count:", analyzer.get_student_count())
print("Average score:", round(analyzer.get_average_score(), 2))
print("Average attendance:", round(analyzer.get_average_attendance(), 2))
print("Average hours studied:", round(analyzer.get_average_hours_studied(), 2))
print("Highest score:", analyzer.get_highest_score())
print("Lowest score:", analyzer.get_lowest_score())
print("Top student:", analyzer.get_top_student())
print("Most studious student:", analyzer.get_most_studious_student())
print("Best attendance student:", analyzer.get_best_attendance_student())

print("\nStudents above score 80:")
for student in analyzer.get_students_above_score(80):
    print(student)
print("\nHigh performers (score > 80 and attendance > 85):")
for student in analyzer.get_high_performers(80, 85):
    print(student)
print("\nStudents below average score:")
for student in analyzer.get_students_below_average_score():
    print(student)
print("\nStudents with attendance below 85:")
for student in analyzer.get_students_with_low_attendance(85):
    print(student)