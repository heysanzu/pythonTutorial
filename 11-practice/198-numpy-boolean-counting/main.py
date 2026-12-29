import numpy as np

marks = np.array([45, 78, 32, 91, 60, 38, 85, 67])
print("passed:", (marks >= 40).sum(), "failed:", (marks < 40).sum())
print("above 70:", np.count_nonzero(marks > 70), "mean of passes:", marks[marks >= 40].mean().round(2))
