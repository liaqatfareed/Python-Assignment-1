students = ["Ali", "Sara", "Ahmed", "Fatima"]

file = open("students.txt", "w")

for name in students:
    file.write(name + "\n")

file.close()
file = open("students.txt", "r")

for name in file:
    print("Hello", name.strip())

file.close()

