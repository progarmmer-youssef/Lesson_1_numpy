import numpy as np


grades = np.array([
    # math, science, arabic
    [30,         40,          55],
    [40,         44,          65],
    [10,         20,          30],
    [34,         45,          78],
    [45 ,        76,          98]
])
student_mean = np.mean(grades, axis=1)
subject_max = np.max(grades, axis=0)
top_sudent = np.argmax(student_mean)

print(f"Mean:",", ".join(f"{x:.2f}" for x in student_mean))
print(type(student_mean))
print("="*30)
print(f"Max:",", ".join(f"{x:.2f}" for x in subject_max))
print(type(subject_max))
print("="*30)
print(f"student: {top_sudent}")
print(type(top_sudent))


