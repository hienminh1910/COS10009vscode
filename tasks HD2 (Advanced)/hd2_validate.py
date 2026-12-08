"""Direct end-to-end check of the crossover model; run after hd2_experiment.py."""
from hd2_experiment import linear_search, binary_search, make_case, write_rows
import random
import statistics
import time
from pathlib import Path


def linear_workload(values, targets):
    return sum(linear_search(values, t) for t in targets)


def binary_workload(values, targets):
    ordered = sorted(values)
    return sum(binary_search(ordered, t) for t in targets)


def timed(workload, values, targets):
    start = time.perf_counter_ns()
    result = workload(values, targets)
    elapsed = (time.perf_counter_ns() - start) / 1000
    return elapsed, result


def main():
    rows = []
    for n in (100, 1000, 10000, 50000):
        for q in (1, 2, 4, 8):
            for trial in range(7):
                values, _ = make_case(n, 3026 + n * 100 + trial)
                rng = random.Random(4026 + n * 100 + trial + q * 1000000)
                linear, binary = [], []
                for batch in range(8):
                    # Exactly half present across each set of eight workloads.
                    targets = [2 * rng.randrange(n) + ((i + batch) % 2) for i in range(q)]
                    rng.shuffle(targets)
                    if (trial + batch) % 2 == 0:
                        l, lr = timed(linear_workload, values, targets)
                        b, br = timed(binary_workload, values, targets)
                    else:
                        b, br = timed(binary_workload, values, targets)
                        l, lr = timed(linear_workload, values, targets)
                    assert lr == br == sum(t % 2 == 0 for t in targets)
                    linear.append(l)
                    binary.append(b)
                rows.append((n, q, trial, statistics.mean(linear), statistics.mean(binary)))
    out = Path(__file__).resolve().parent
    write_rows(out / 'hd2_validation.csv', ('n','queries','trial','linear_total_us','sort_binary_total_us'), rows)
    summary = []
    for n in (100, 1000, 10000, 50000):
        for q in (1, 2, 4, 8):
            group = [r for r in rows if r[:2] == (n,q)]
            l = [r[3] for r in group]
            b = [r[4] for r in group]
            row = (n,q,statistics.mean(l),statistics.stdev(l),statistics.mean(b),statistics.stdev(b))
            summary.append(row)
            print(row)
    write_rows(out / 'hd2_validation_summary.csv', ('n','queries','linear_mean_us','linear_sd_us','sort_binary_mean_us','sort_binary_sd_us'), summary)


if __name__ == '__main__':
    main()
