# Marksheet Calculator

print("===== Student Marksheet =====")

name = input("Enter Student Name: ")

english = float(input("Enter English Marks: "))
math = float(input("Enter Math Marks: "))
science = float(input("Enter Science Marks: "))
urdu = float(input("Enter Urdu Marks: "))
computer = float(input("Enter Computer Marks: "))

total = english + math + science + urdu + computer
percentage = (total / 500) * 100

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "Fail"

print("\n===== Marksheet =====")
print("Student Name :", name)
print("English      :", english)
print("Math         :", math)
print("Science      :", science)
print("Urdu         :", urdu)
print("Computer     :", computer)
print("--------------------------")
print("Total Marks  :", total, "/500")
print("Percentage   :", round(percentage, 2), "%")
print("Grade        :", grade)