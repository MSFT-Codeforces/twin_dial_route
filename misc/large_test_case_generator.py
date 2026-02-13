
import sys
import random

random.seed(123456)

def emit_input(idx, t, cases):
    out = sys.stdout
    out.write(f"Input {idx}:\n")
    out.write(str(t) + "\n")
    for (n, arr) in cases:
        out.write(str(n) + "\n")
        out.write(" ".join(map(str, arr)) + "\n")
    if idx != 10:
        out.write("\n")

def shuffled(arr):
    arr = list(arr)
    random.shuffle(arr)
    return arr

def main():
    sys.stdout.write("Test Cases:\n")

    MAX_2N = 200000
    n = MAX_2N // 2

    # 1) Max n, all equal (energy 0; ways = (2n)!)
    arr1 = [123456789] * MAX_2N
    emit_input(1, 1, [(n, arr1)])

    # 2) Max n, exactly two values balanced (n zeros, n 1e9), shuffled
    arr2 = [0] * n + [10**9] * n
    arr2 = shuffled(arr2)
    emit_input(2, 1, [(n, arr2)])

    # 3) Max n, two values but unbalanced counts (100001 of x, 99999 of y), shuffled
    arr3 = [7] * (n + 1) + [8] * (n - 1)
    arr3 = shuffled(arr3)
    emit_input(3, 1, [(n, arr3)])

    # 4) Max n, all distinct, sorted increasing (0..199999)
    arr4 = list(range(MAX_2N))
    emit_input(4, 1, [(n, arr4)])

    # 5) Max n, all distinct, pseudo-random permutation via modular arithmetic + shuffle
    # (Distinct because gcd(step, 1e9)=1 and i range is small)
    step = 1_000_003
    arr5 = [(i * step) % 1_000_000_000 for i in range(MAX_2N)]
    arr5 = shuffled(arr5)
    emit_input(5, 1, [(n, arr5)])

    # 6) Many test cases: t as large as possible with n=2 (2n=4 each), varied patterns
    # sum(2n)=200000 => t=50000
    t6 = 50000
    cases6 = []
    for i in range(t6):
        nn = 2
        typ = i % 5
        if typ == 0:
            arr = [0, 0, 0, 0]                         # all equal
        elif typ == 1:
            arr = [10**9, 10**9, 10**9, 10**9]         # all equal max
        elif typ == 2:
            arr = [0, 0, 10**9, 10**9]                 # two values
        elif typ == 3:
            arr = [0, 10**9, 0, 10**9]                 # alternating extremes
        else:
            arr = [i % 100, i % 100, (i + 1) % 100, (i + 2) % 100]  # small duplicates
        random.shuffle(arr)
        cases6.append((nn, arr))
    emit_input(6, t6, cases6)

    # 7) Max n, heavy duplicates around a boundary + small fraction extremes, shuffled
    # 99000 of 5e8, 99000 of 5e8+1, 1000 of 0, 1000 of 1e9
    arr7 = [500_000_000] * 99_000 + [500_000_001] * 99_000 + [0] * 1_000 + [10**9] * 1_000
    arr7 = shuffled(arr7)
    emit_input(7, 1, [(n, arr7)])

    # 8) Max n, "zigzag extremes" but all distinct: small increasing + large decreasing
    arr8 = list(range(n)) + [10**9 - 1 - i for i in range(n)]
    # Keep structured order (not shuffled) to catch solutions depending on input order.
    emit_input(8, 1, [(n, arr8)])

    # 9) Max n, four big clusters (extremes + mid values), shuffled
    arr9 = [0] * 50_000 + [10**9] * 50_000 + [123] * 50_000 + [10**9 - 123] * 50_000
    arr9 = shuffled(arr9)
    emit_input(9, 1, [(n, arr9)])

    # 10) Max n, four repeated values (many symmetric/tie possibilities), shuffled
    arr10 = [1] * 50_000 + [2] * 50_000 + [999_999_998] * 50_000 + [999_999_999] * 50_000
    arr10 = shuffled(arr10)
    emit_input(10, 1, [(n, arr10)])

if __name__ == "__main__":
    main()
