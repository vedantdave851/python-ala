print("Quiz Result")

score = int(input("Enter score: "))

if score >= 80:
    grade = "A"
elif score >= 60:
    grade = "B"
else:
    grade = "C"

print("Grade:", grade)

for i in range(2):
    print("Finished")

print("End")