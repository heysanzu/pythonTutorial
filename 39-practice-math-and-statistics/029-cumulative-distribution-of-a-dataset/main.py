data = [12, 15, 11, 18, 15, 20, 11, 14]
for x in sorted(set(data)):
    share = sum(v <= x for v in data) / len(data)
    print(f"{x:>3} {share:.2f} {'#' * round(share * 20)}")
