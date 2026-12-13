import re

def solve(pattern):
    regex = re.compile(r'(100+1+|01)+')
    return "YES" if regex.fullmatch(pattern) else "NO"

if __name__ == "__main__":
    import sys

    input = sys.stdin.readline

    T = int(input())
    patterns = [input().rstrip() for _ in range(T)]

    for i in range(T):
        print(solve(patterns[i]))
