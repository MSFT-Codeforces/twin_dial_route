
def format_input(cases):
    lines = [str(len(cases))]
    for n, b in cases:
        lines.append(str(n))
        lines.append(" ".join(map(str, b)))
    return "\n".join(lines)

tests = []

# Input 1: n=2, small distinct
tests.append(format_input([
    (2, [1, 4, 2, 7])
]))

# Input 2: n=2, all equal
tests.append(format_input([
    (2, [5, 5, 5, 5])
]))

# Input 3: n=3, all equal (zeros)
tests.append(format_input([
    (3, [0, 0, 0, 0, 0, 0])
]))

# Input 4: n=3, two values balanced (3 of each), mixed order
tests.append(format_input([
    (3, [8, 3, 8, 3, 3, 8])
]))

# Input 5: n=3, two values unbalanced (4 of 1, 2 of 9)
tests.append(format_input([
    (3, [1, 9, 1, 1, 9, 1])
]))

# Input 6: n=4, all distinct 0..7
tests.append(format_input([
    (4, [0, 1, 2, 3, 4, 5, 6, 7])
]))

# Input 7: n=4, duplicates concentrated around a boundary (many 2s/3s)
tests.append(format_input([
    (4, [1, 2, 2, 2, 2, 3, 3, 4])
]))

# Input 8: n=4, zigzag extremes (0 and 10 repeated)
tests.append(format_input([
    (4, [0, 10, 0, 10, 0, 10, 0, 10])
]))

# Input 9: n=5, highly skewed (many zeros, one large, one medium)
tests.append(format_input([
    (5, [0, 0, 0, 0, 0, 0, 0, 0, 50, 7])
]))

# Input 10: n=5, multiple duplicate groups
tests.append(format_input([
    (5, [1, 1, 1, 1, 2, 2, 2, 3, 3, 4])
]))

# Input 11: n=6, mixed small repeats (pi-ish digits)
tests.append(format_input([
    (6, [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8])
]))

# Input 12: n=6, includes extremes 0 and 1e9 + small values (overflow check)
tests.append(format_input([
    (6, [0, 0, 0, 0, 10**9, 10**9, 10**9, 10**9, 1, 2, 3, 4])
]))

# Input 13: multi-test (t=3), all n=2 with different patterns
tests.append(format_input([
    (2, [2, 9, 4, 7]),       # distinct
    (2, [6, 6, 6, 6]),       # all equal
    (2, [1, 1, 8, 8]),       # two values balanced for n=2
]))

# Input 14: multi-test (t=5), many tiny cases to stress per-test handling
tests.append(format_input([
    (2, [0, 1, 0, 1]),        # duplicates
    (2, [3, 5, 8, 13]),       # distinct
    (2, [2, 2, 9, 9]),        # balanced duplicates
    (2, [7, 7, 7, 7]),        # all equal
    (2, [0, 10**9, 0, 10**9]) # extremes
]))

# Input 15: n=7 (still small), mixed duplicates
tests.append(format_input([
    (7, [1, 2, 2, 3, 3, 3, 4, 4, 5, 5, 6, 7, 7, 8])
]))

print("Test Cases:")
for i, inp in enumerate(tests, 1):
    print(f"Input {i}:")
    print(inp)
    if i != len(tests):
        print()
