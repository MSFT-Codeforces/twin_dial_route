
import sys
import re

INT_RE = re.compile(r"-?\d+$")

def is_int_token(tok: str) -> bool:
    return bool(INT_RE.match(tok))

def main():
    try:
        lines = sys.stdin.read().splitlines()

        # Strict: no empty/blank lines allowed
        if any(line.strip() == "" for line in lines):
            print("False")
            return

        if len(lines) < 1:
            print("False")
            return

        first = lines[0].strip().split()
        if len(first) != 1 or not is_int_token(first[0]):
            print("False")
            return

        t = int(first[0])
        if not (1 <= t <= 2 * 10**5):
            print("False")
            return

        # Strict: each test case must occupy exactly two lines
        expected_lines = 1 + 2 * t
        if len(lines) != expected_lines:
            print("False")
            return

        total_2n = 0
        idx = 1
        for _ in range(t):
            # Line for n
            parts_n = lines[idx].strip().split()
            if len(parts_n) != 1 or not is_int_token(parts_n[0]):
                print("False")
                return
            n = int(parts_n[0])
            if n < 2:
                print("False")
                return
            idx += 1

            # Line for b_1..b_{2n}
            parts_b = lines[idx].strip().split()
            if len(parts_b) != 2 * n:
                print("False")
                return
            for tok in parts_b:
                if not is_int_token(tok):
                    print("False")
                    return
                val = int(tok)
                if not (0 <= val <= 10**9):
                    print("False")
                    return
            idx += 1

            total_2n += 2 * n
            if total_2n > 2 * 10**5:
                print("False")
                return

        print("True")
    except Exception:
        print("False")

if __name__ == "__main__":
    main()
