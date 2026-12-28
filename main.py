"""Team integration gate. Run only after all four modules are ready."""
import csv
from pathlib import Path
from src.cases import make_cases
from src.iterative import iterative_search
from src.recursive import recursive_search
from src.measure import measure


def run():
    data, cases = make_cases()
    if data != [15, 28, 7, 45, 12, 36, 81, 23, 54, 19] or cases != [
        ('First', 15, 0), ('Middle', 36, 5), ('Last', 19, 9), ('Absent', 99, -1)
    ]:
        raise ValueError('Check the shared input contract')
    rows = []
    for i, (label, key, expected) in enumerate(cases):
        jobs = [('Iterative', iterative_search), ('Recursive', recursive_search)]
        if i % 2:
            jobs.reverse()
        for name, search in jobs:
            original = data.copy()
            result, mean_us = measure(search, data, key)
            comparisons = 10 if expected == -1 else expected + 1
            advances = 10 if expected == -1 else expected
            if result != (expected, comparisons + advances, comparisons) or data != original:
                raise ValueError((label, name, result))
            if not 0 < mean_us < float('inf'):
                raise ValueError('Invalid time')
            rows.append([len(data), label, key, name, *result, mean_us])
    Path('results').mkdir(exist_ok=True)
    with open('results/comparison.csv', 'w', newline='') as output:
        writer = csv.writer(output)
        writer.writerow(['N','Case','Key','Algorithm','Index','Operations','Comparisons','Mean_us'])
        writer.writerows(rows)
    for row in rows:
        print(*row)


if __name__ == '__main__':
    try:
        run()
    except NotImplementedError as error:
        raise SystemExit(f'Pending module: {error}')
