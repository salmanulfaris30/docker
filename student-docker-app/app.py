
# Student Marks Calculator
# Python Docker Project

from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

print(Fore.CYAN + "===================================")
print(Fore.GREEN + "     STUDENT MARKS CALCULATOR")
print(Fore.CYAN + "===================================")

# Student details
student_name = "Arun"

# Subject marks
maths = 85
science = 90
english = 78
computer = 95
social = 88

# Calculate total and average
total = maths + science + english + computer + social
average = total / 5

# Display results
print(Fore.YELLOW + "\nStudent Name:", student_name)

print(Fore.WHITE + "\nSubject Marks:")
print("Mathematics:", maths)
print("Science:", science)
print("English:", english)
print("Computer:", computer)
print("Social Science:", social)

print(Fore.CYAN + "\n-----------------------------------")

print(Fore.GREEN + "Total Marks:", total)
print(Fore.GREEN + "Average Marks:", average)

# Grade calculation
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
else:
    grade = "Needs Improvement"

print(Fore.MAGENTA + "Grade:", grade)

print(Fore.CYAN + "===================================")
print(Fore.GREEN + "Student Report Generated Successfully!")

