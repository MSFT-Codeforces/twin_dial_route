
import os
from typing import Tuple, List

MOD = 10**9 + 7


def _normalize_newlines(s: str) -> str:
    # Normalize Windows/Mac newlines to '\n'
    return s.replace("\r\n", "\n").replace("\r", "\n")


def _parse_input_cases(input_text: str) -> Tuple[int, List[int]]:
    """
    Parse input just enough to know t and each n (for per-case range checks).
    Returns (t, ns).
    """
    toks = input_text.split()
    if not toks:
        raise ValueError("Input is empty")

    try:
        t = int(toks[0])
    except Exception:
        raise ValueError("Input: failed to parse t as integer")

    ns: List[int] = []
    idx = 1
    for case in range(1, t + 1):
        if idx >= len(toks):
            raise ValueError(f"Input: not enough tokens to read n for case {case}")
        try:
            n = int(toks[idx])
        except Exception:
            raise ValueError(f"Input: failed to parse n as integer for case {case}")
        idx += 1
        ns.append(n)

        need = 2 * n
        if idx + need > len(toks):
            raise ValueError(f"Input: not enough tokens to read 2n values for case {case}")
        idx += need

    return t, ns


def _is_int_token(tok: str) -> bool:
    # Strict integer token: optional leading '+' or '-', then digits.
    if tok == "":
        return False
    if tok[0] in "+-":
        return len(tok) > 1 and tok[1:].isdigit()
    return tok.isdigit()


def check(input_text: str, output_text: str) -> Tuple[bool, str]:
    """
    Validates contestant output format and basic constraints implied by the statement.
    Does NOT verify optimality (min_energy / ways correctness).
    """
    try:
        t, ns = _parse_input_cases(input_text)
    except ValueError as e:
        # Official inputs are assumed valid, but keep checker robust.
        return (False, f"Invalid input file: {e}")

    out = _normalize_newlines(output_text)

    # Allow a single trailing newline at EOF, but nothing more.
    if out.endswith("\n"):
        out = out[:-1]
        if out.endswith("\n"):
            return (False, "Output has extra trailing blank lines (more than one trailing newline)")

    if out == "":
        return (False, f"Expected {t} lines, got 0")

    lines = out.split("\n")
    if len(lines) != t:
        return (False, f"Expected exactly {t} lines, got {len(lines)}")

    for i in range(t):
        case_no = i + 1
        line = lines[i]

        if line == "":
            return (False, f"Case {case_no}: empty line; expected 'min_energy ways'")

        # Strict: no leading/trailing whitespace (spaces/tabs/etc.).
        if line != line.strip():
            return (False, f"Case {case_no}: leading/trailing whitespace is not allowed")

        # Tokens must be exactly two integers on the line.
        parts = line.split()  # split on any internal whitespace
        if len(parts) != 2:
            return (False, f"Case {case_no}: expected exactly 2 tokens on the line, got {len(parts)}")

        a_tok, w_tok = parts
        if not _is_int_token(a_tok):
            return (False, f"Case {case_no}: min_energy is not a valid integer token: '{a_tok}'")
        if not _is_int_token(w_tok):
            return (False, f"Case {case_no}: ways is not a valid integer token: '{w_tok}'")

        try:
            min_energy = int(a_tok)
            ways = int(w_tok)
        except Exception:
            return (False, f"Case {case_no}: failed to parse integers")

        n = ns[i]
        if n < 2:
            # Not expected per constraints, but avoid nonsensical bounds.
            return (False, f"Case {case_no}: invalid n={n} in input (expected n>=2)")

        # Energy bounds from b_i in [0..1e9]:
        # per edge <= 2e9, total <= 2e9*(n-1)
        max_energy = 2_000_000_000 * (n - 1)

        if min_energy < 0:
            return (False, f"Case {case_no}: min_energy must be nonnegative, got {min_energy}")
        if min_energy > max_energy:
            return (False, f"Case {case_no}: min_energy={min_energy} exceeds maximum possible {max_energy} for n={n}")

        # Ways must be output modulo 1e9+7; enforce canonical range.
        if ways < 0 or ways >= MOD:
            return (False, f"Case {case_no}: ways must be in range [0..{MOD-1}] (mod 1e9+7), got {ways}")

    return (True, "OK")


if __name__ == "__main__":
    in_path = os.environ.get("INPUT_PATH")
    out_path = os.environ.get("OUTPUT_PATH")
    if not in_path or not out_path:
        raise SystemExit("Missing INPUT_PATH or OUTPUT_PATH environment variables")
    with open(in_path, "r", encoding="utf-8") as f:
        input_text = f.read()
    with open(out_path, "r", encoding="utf-8") as f:
        output_text = f.read()
    ok, _ = check(input_text, output_text)
    print("True" if ok else "False")
