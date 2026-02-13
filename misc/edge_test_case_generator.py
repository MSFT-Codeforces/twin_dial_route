
import sys
from itertools import repeat, chain

def print_block(idx, lines_iter):
    sys.stdout.write(f"Input {idx}:\n")
    for line in lines_iter:
        sys.stdout.write(line + "\n")
    sys.stdout.write("\n")

def single_case(n, b):
    yield "1"
    yield str(n)
    yield " ".join(map(str, b))

def multi_case(cases):
    yield str(len(cases))
    for n, b in cases:
        yield str(n)
        yield " ".join(map(str, b))

def input14_many_small_tests():
    # Stress many testcases: max t under sum(2n)<=2e5 when n=2 => t<=50000
    t = 50000
    yield str(t)
    for j in range(t):
        a = j % 1000
        yield "2"
        # 4 cores, some duplicates, small spread to vary patterns
        yield f"{a} {a} {a+1} {a+2}"

def input15_large_two_value_balanced():
    # Large n with heavy duplicates: n zeros and n ones => 2n numbers
    n = 100000
    yield "1"
    yield str(n)
    # 100000 zeros followed by 100000 ones (cores distinct by index)
    yield " ".join(chain(repeat("0", n), repeat("1", n)))

def main():
    sys.stdout.write("Test Cases:\n")

    # 1) Minimum n, all equal => energy 0, ways should be (2n)!
    print_block(1, single_case(2, [0, 0, 0, 0]))

    # 2) Minimum n, extremes balanced duplicates
    print_block(2, single_case(2, [0, 0, 10**9, 10**9]))

    # 3) Minimum n, unbalanced duplicates (n+1 of same value)
    print_block(3, single_case(2, [5, 5, 5, 10]))

    # 4) Small n, all equal at max value
    print_block(4, single_case(3, [10**9] * 6))

    # 5) Two-value multiset with counts exactly n and n (n=3)
    print_block(5, single_case(3, [0, 0, 0, 7, 7, 7]))

    # 6) Small n, all distinct
    print_block(6, single_case(3, [1, 2, 3, 4, 5, 6]))

    # 7) Duplicates concentrated around a "boundary" (many equal medians)
    print_block(7, single_case(4, [1, 2, 2, 2, 2, 3, 4, 5]))

    # 8) Zigzag extremes in input order (multiset of 0 and 1e9)
    print_block(8, single_case(4, [0, 10**9, 0, 10**9, 0, 10**9, 0, 10**9]))

    # 9) Highly skewed distribution: 9 zeros and one 1e9 (n=5, 2n=10)
    print_block(9, single_case(5, [0]*9 + [10**9]))

    # 10) Mixed duplicates across several values
    print_block(10, single_case(5, [1, 1, 1, 2, 2, 2, 3, 3, 4, 5]))

    # 11) Wide-range "paired extremes" pattern, includes 0 and 1e9
    b11 = [0, 10**9, 1, 10**9-1, 2, 10**9-2, 3, 10**9-3, 4, 10**9-4, 5, 10**9-5]
    print_block(11, single_case(6, b11))

    # 12) Multiple testcases in one input (reset-state check)
    cases12 = [
        (2, [9, 9, 9, 9]),
        (4, [1, 1, 2, 2, 3, 3, 4, 4]),  # sorted duplicates
    ]
    print_block(12, multi_case(cases12))

    # 13) Same multiset as (12) second case but reversed order (order-independence)
    print_block(13, single_case(4, [4, 4, 3, 3, 2, 2, 1, 1]))

    # 14) Many tiny tests: t=50000, n=2 each (I/O + per-test overhead)
    print_block(14, input14_many_small_tests())

    # 15) Large n with heavy duplicates (0/1 balanced) to stress factorial/mod counting
    print_block(15, input15_large_two_value_balanced())

if __name__ == "__main__":
    main()
