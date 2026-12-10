import numpy as np

scores = np.array([
    [56, 78, 90],
    [45, 88, 67],
    [90, 92, 85],
    [33, 40, 58]
])

# Average marks for each student and indices of students averaging at least 70
student_averages = np.mean(scores, axis=1)
eligible_student_indices = np.where(student_averages >= 70)[0]

# Add 5 marks to the first subject, with a maximum of 100
updated_first_subject = np.minimum(scores[:, 0] + 5, 100)

# Highest mark in each subject
highest_by_subject = np.max(scores, axis=0)

print("Student averages:", student_averages)
print("Indices with average >= 70:", eligible_student_indices)
print("Updated first-column marks:", updated_first_subject)
print("Highest mark in each subject:", highest_by_subject)