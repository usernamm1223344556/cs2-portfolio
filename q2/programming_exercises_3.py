schoolstuff = ["Glue", "Scissors", "Paper"]

print("Original Supplies:", schoolstuff)
# OG List
schoolstuff.append("Tape")
print("After Adding Tape:", schoolstuff)
# New List with Tape
schoolstuff.insert(1, "Markers")
print("After Inserting Markers:", schoolstuff)
# New List with Markers
schoolstuff.remove("Glue")
print("After Removing Glue:", schoolstuff)
# New List without Glue
print("Total Supplies:", len(schoolstuff))
# The total

attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]

print("Classroom Attendance Counter")
for j in range(len(attendance)):
    print(f"Student {j + 1}: {attendance[j]}")
# classroom attendance counter, with "Student n:"
print("\nAttendance Summary")
print("Total Students:", len(attendance))
print("Present Students:", attendance.count("Present"))
print("Absent Students:", attendance.count("Absent"))
# SUMMARY
