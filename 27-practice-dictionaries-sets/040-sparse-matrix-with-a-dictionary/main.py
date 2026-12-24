sparse = {(0, 3): 5, (2, 1): 7, (4, 4): 9}

def get(row, col):
    return sparse.get((row, col), 0)

print(get(0, 3), get(1, 1), get(4, 4))
print("stored cells:", len(sparse), "out of", 5 * 5)
