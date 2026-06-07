student = []

while True:
    try:
        name = input("Enter name: ")
        grade = float(input("Enter grade: "))
    except ValueError:
        print("Error: Wrong value")
        continue

    student.append((name, grade))

    user = input("Do you want to continue? y/n: ")
    if user == "n":
        print("Good bye")
        break

print("Your list Before order:")
for i in range(len(student)):
    print(i + 1, "-", student[i][0], ":", student[i][1])


n = len(student)

for i in range(n):
    for j in range(n - 1):
        if student[j][1] < student[j + 1][1]:
            student[j], student[j + 1] = student[j + 1], student[j]

print("Your list After order:")
for i in range(n):
    print(i + 1, "-", student[i][0], ":", student[i][1])