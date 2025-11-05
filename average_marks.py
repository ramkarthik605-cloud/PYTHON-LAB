marks = []
for i in range(5):
    m = float(input(f"Enter marks of subject {i+1}: "))
    marks.append(m)

average = sum(marks) / 5
print("Average marks:", average)