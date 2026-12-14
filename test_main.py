"""Small checks for the MST solver: python3 test_main.py"""

from main import solve

CASES = [
    # (input, expected)
    (b"4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 4\n1 3 5\n", 6),
    (b"3 1\n0 1 7\n", -1),                       # disconnected
    (b"5 6\n0 1 2\n1 2 2\n2 3 2\n3 4 2\n0 4 9\n1 3 1\n", 7),
    (b"1 0\n", 0),                               # single vertex
    (b"2 0\n", -1),                              # no edges
    (b"2 3\n0 1 9\n1 0 4\n0 1 4\n", 4),          # parallel edges
    (b"3 4\n0 0 0\n0 1 10\n1 1 0\n1 2 10\n", 20),  # self-loops
    (b"3 3\n0 1 7\n1 2 7\n0 2 7\n", 14),         # equal weights
    (b"4 4\n0 1 0\n1 2 0\n2 3 0\n0 3 0\n", 0),   # zero weights
    (b"3 3\n0 1 4611686018427387903\n1 2 4611686018427387902\n"
     b"0 2 4611686018427387903\n", 9223372036854775805),  # past 2^63
]

for text, expected in CASES:
    got = solve(text)
    assert got == expected, (text, expected, got)

print(f"{len(CASES)} tests passed")
