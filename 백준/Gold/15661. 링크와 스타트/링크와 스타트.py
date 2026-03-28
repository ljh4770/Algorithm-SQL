def get_diff():
    global N, matrix

    start, link = 0, 0
    for i in range(N):
        for j in range(N):
            if team_start[i] and team_start[j]:
                start += matrix[i][j]
            elif not team_start[i] and not team_start[j]:
                link += matrix[i][j]

    return abs(start - link)

def tracking(idx, cnt):
    global N, team_start, answer

    if idx == N:
        if cnt > 0:
            answer = min(answer, get_diff())
        return

    team_start[idx] = True
    tracking(idx + 1, cnt + 1)

    team_start[idx] = False
    tracking(idx + 1, cnt)

if __name__ == '__main__':
    import sys
    input = sys.stdin.readline


    N = int(input()) # N: [4, 20]
    matrix = [[*map(int, input().split())] for _ in range(N)]

    # build a array to indicate team belonging
    team_start = [False for _ in range(N)] # set of idx of person

    answer = float('inf') # minimal diff

    tracking(0, 0)

    print(answer)
