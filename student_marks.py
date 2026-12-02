maths = float(input("Enter Mathematics marks: "))
python_marks = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

total = maths + python_marks + chemistry
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
