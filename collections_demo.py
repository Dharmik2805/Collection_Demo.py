# collections_demo.py
# Internship Task 6: Lists, Tuples & Sets

# 1. List of student names with some duplicates
students_list = ["Rohit", "Anika", "Meera", "Rohit", "Karan"]
print("Initial student list:", students_list)

# 2. Add, remove, sort
students_list.append("Isha")
students_list.remove("Karan")
students_list.sort()
print("Updated and sorted list:", students_list)

# 3. Tuple for fixed values
marks = (88, 76, 95, 82)
print("Marks tuple (immutable):", marks)

# 4. Convert list to set to remove duplicates
unique_students_set = set(students_list)
print("Unique students set:", unique_students_set)

# 5. Set operations
english_students = {"Rohit", "Meera", "Isha", "Sam"}
history_students = {"Anika", "Isha", "Sam", "Neha"}

print("English students:", english_students)
print("History students:", history_students)

# Union
all_subject_students = english_students.union(history_students)
print("All students (union):", all_subject_students)

# Intersection
common_subject_students = english_students.intersection(history_students)
print("Students in both subjects:", common_subject_students)

# Difference
only_english = english_students.difference(history_students)
print("Students only in English:", only_english)

# 6. Iterate over collections
print("Iterating over students list:")
for student in students_list:
    print("*", student)

print("Iterating over marks tuple:")
for mark in marks:
    print("*", mark)

# 7. Compare mutable vs immutable
print("\nList (mutable) can change:", students_list)
print("Tuple (immutable) cannot change:", marks)

# 8. Formatted output
print("\nFormatted Student List:")
for index, student in enumerate(students_list, start=1):
    print(f"{index}. {student}")