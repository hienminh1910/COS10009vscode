"""Reproducible linear versus binary search benchmark; standard library only.
AI-assisted demonstration. Review, acknowledge assistance and rerun before submission.
"""
import csv
import math
import platform
import random
import statistics
import time
from pathlib import Path


def linear_search(values, target):
    index = 0
    while index < len(values):
        if values[index] == target:
            return True
        index += 1
    return False


def binary_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return True
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return False


def verify_searches():
    for values in ([], [2], [2, 4, 6], [2, 2, 4]):
        for target in (-1, 2, 3, 4, 6, 7):
            assert linear_search(values, target) == (target in values)
            assert binary_search(sorted(values), target) == (target in values)


def make_case(n, seed):
    rng = random.Random(seed)
    values = list(range(0, 2 * n, 2))
    rng.shuffle(values)
    # 128 present even integers and 128 absent odd integers, shuffled.
    targets = [2 * rng.randrange(n) for _ in range(128)]
    targets += [2 * rng.randrange(n) + 1 for _ in range(128)]
    rng.shuffle(targets)
    return values, targets


def time_search(search, values, targets):
    start = time.perf_counter_ns()
    count = sum(search(values, target) for target in targets)
    elapsed = time.perf_counter_ns() - start
    assert count == len(targets) // 2
    return elapsed / 1000 / len(targets)


def time_sort(values):
    start = time.perf_counter_ns()
    ordered = sorted(values)
    elapsed = time.perf_counter_ns() - start
    return ordered, elapsed / 1000


def run_trial(n, trial):
    values, targets = make_case(n, 2026 + n * 100 + trial)
    ordered, sort_us = time_sort(values)
    if trial % 2 == 0:
        linear_us = time_search(linear_search, values, targets)
        binary_us = time_search(binary_search, ordered, targets)
    else:
        binary_us = time_search(binary_search, ordered, targets)
        linear_us = time_search(linear_search, values, targets)
    return (n, trial, sort_us, linear_us, binary_us)


def write_rows(path, header, rows):
    with path.open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def summarize(rows, sizes):
    summaries = []
    for n in sizes:
        group = [row for row in rows if row[0] == n]
        sort, linear, binary = ([row[i] for row in group] for i in (2, 3, 4))
        s, l, b = map(statistics.mean, (sort, linear, binary))
        crossover = math.floor(s / (l - b)) + 1 if l > b else None
        summaries.append((n, s, statistics.stdev(sort), l, statistics.stdev(linear),
                          b, statistics.stdev(binary), crossover))
    return summaries


def main():
    verify_searches()
    sizes = (100, 1000, 10000, 50000)
    # Untimed warm-up, followed by 7 measured trials per size.
    run_trial(100, -1)
    rows = [run_trial(n, trial) for n in sizes for trial in range(7)]
    out = Path(__file__).resolve().parent
    write_rows(out / 'hd2_raw_results.csv',
               ('n', 'trial', 'sort_us', 'linear_us_per_query', 'binary_us_per_query'), rows)
    summaries = summarize(rows, sizes)
    write_rows(out / 'hd2_summary.csv', ('n', 'sort_mean_us', 'sort_sd_us',
               'linear_mean_us', 'linear_sd_us', 'binary_mean_us', 'binary_sd_us',
               'estimated_break_even_queries'), summaries)
    print(platform.python_implementation(), platform.python_version(), platform.platform())
    for row in summaries:
        print(row)


if __name__ == '__main__':
    main()
