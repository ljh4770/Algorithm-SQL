import math


def is_square(num):
    r = math.isqrt(num)
    return r * r == num


def solve(N, M, matrix):
    answer = -1
    for r in range(N):
        for c in range(M):
            if is_square(int(matrix[r][c])):
                answer = max(answer, int(matrix[r][c]))
            for dr in range(-N + 1, N):
                for dc in range(-M + 1, M):
                    if dr == dc == 0:
                        continue
                    number = ""
                    i, j = r, c
                    while 0 <= i < N and 0 <= j < M:
                        number += matrix[i][j]
                        num = int(number)
                        if is_square(num):
                            answer = max(answer, num)
                        i += dr
                        j += dc
    return answer


if __name__ == "__main__":
    import sys

    input = sys.stdin.readline

    N, M = map(int, input().split())
    matrix = [input().rstrip() for _ in range(N)]

    print(solve(N, M, matrix))
