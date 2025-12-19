import csv
from reader import read_custom

data = read_custom("output.cstm")

cols = list(data.keys())
rows = zip(*data.values())

with open("back.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(cols)
    writer.writerows(rows)

print("Custom converted back to CSV")
