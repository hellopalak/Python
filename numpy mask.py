import numpy as np

# print(np.__version__)
# print(np.array([1, 2, 3]))
marks = np.array([35, 80, 45, 90, 60])
mask=(marks >= 40) & (marks <= 80)
print (mask)
print (marks[mask])