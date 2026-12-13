import sys
import csv


def number(text):
    try:
        return float(text)
    except ValueError:
        return None


def mapper(positions):
    airline, cancelled, diverted, late = positions
    for row in csv.reader(sys.stdin):
        if len(row) <= max(positions):
            continue
        code = row[airline].strip()
        if code == "" or code == "Reporting_Airline":
            continue
        done = number(row[cancelled]) == 0 and number(row[diverted]) == 0 and number(row[late]) is not None
        isLate = done and number(row[late]) == 1
        print(f"{code}\t1\t{int(done)}\t{int(isLate)}")


def reducer():
    current = None
    totals = [0, 0, 0]
    for line in sys.stdin:
        parts = line.rstrip("\n").split("\t")
        if len(parts) != 4:
            continue
        key = parts[0]
        values = [int(v) for v in parts[1:]]
        if key != current and current is not None:
            print(current, *totals, sep="\t")
            totals = [0, 0, 0]
        current = key
        totals = [t + v for t, v in zip(totals, values)]
    if current is not None:
        print(current, *totals, sep="\t")


if __name__ == "__main__":
    if sys.argv[1] == "map":
        mapper([int(x) for x in sys.argv[2:6]])
    else:
        reducer()
