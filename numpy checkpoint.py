import numpy as np

scores = np.array([
    [45, 65, 80],
    [90, 55, 70],
    [35, 85, 60],
    [75, 95, 50]
])

# Select only the students whose average score across all three subjects is at least 65.
a=np.mean(scores,axis=1)
mask=(a>=65)
selected=scores[mask]
print (selected)

# Take the selected students' scores and reshape them into a 2D array with 3 columns.
result=selected.reshape(-1,3)
print(result)

# Calculate the average score of each subject among the selected students.
avg=np.mean(result,axis=0)
print(avg)

# From the original scores array, select all individual scores greater than or equal to 80.
mask1=(scores>=80)
print(scores[mask1])