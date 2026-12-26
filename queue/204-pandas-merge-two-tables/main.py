import pandas as pd

students = pd.DataFrame({"id": [1, 2, 3], "name": ["Ana", "Raj", "Lee"]})
marks = pd.DataFrame({"id": [1, 2, 4], "marks": [88, 72, 90]})
print(pd.merge(students, marks, on="id", how="inner"))
print(pd.merge(students, marks, on="id", how="left"))
