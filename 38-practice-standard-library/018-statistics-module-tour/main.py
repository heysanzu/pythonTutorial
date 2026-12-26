import statistics as st

data = [4, 8, 15, 16, 23, 42, 8]
print(st.mean(data), st.median(data), st.mode(data))
print(round(st.stdev(data), 3), round(st.variance(data), 3))
print(st.quantiles(data, n=4))
