students = ["Fiona", "Winter", "Ayden", "Isaac", "Loshini"]
print("\n1. Displaying all students: ")
for i, name in enumerate(students, start=1):
    print(f"{i}. {name}")

students.append("Isaac")
print("\n2. After append:", students)

students.insert(2, "Imaad")
print("3. After insert:", students)

students.remove("Ayden")
print("4. After remove:", students)

removed_student = students.pop()
print("5. Removed stydent:", removed_student)
print("  After pop:", students)

students.sort()
print("6. Sorted List:", students)

students.reverse()
print("7. Reserved List:", students)

count = students.count("Anika")

count = students.count("Anika")
print("8. count of 'Anika': ", count)

print("9. Total students:", len(students))

print("\n10. Students with names longer than 5 letters:")
for name in students:
    if len(name) > 5:
        print("-", name)
print("\nFinal list:", students)