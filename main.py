marks = []
num = int(input("Enter number of subjects: "))
if num <= 0:
    print("Invalid number of subjects")
for i in range(num):
    mark = int(input("Enter your marks: "))
    if mark < 0 or mark > 100:
        print("Invalid marks")
    marks.append(mark)
print(marks)
print(f"Total marks are {sum(marks)}")
average_marks = sum(marks)/len(marks)
print(f"Average marks are {average_marks}")
print(f"Highest marks are {max(marks)}")
print(f"Lowest marks are {min(marks)}")
if average_marks >= 33:
    print("You have passed the exam")
else:
    print("You have failed the exam")
if average_marks >= 90:
    print("You got A grade")
elif average_marks >= 75:
    print("You got B grade")
elif average_marks >= 60:
    print("You got C grade")
elif average_marks >= 50:
    print("You got D grade")
else:
    print("You got F grade")