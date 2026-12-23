# [BOJ] 토마토 / Gold 5 / 30m
import sys
from collections import deque

M,N = map(int, sys.stdin.readline().split())

board = [[0 for _ in range(M)] for _ in range(N)]

queue = deque()

for i in range(N):
    line = list(map(int, sys.stdin.readline().split()))
    board[i] = line

    for j in range(M):
        if board[i][j] == 1:
            queue.append((i,j))

direction = [
    (0,1),
    (0,-1),
    (1,0),
    (-1,0)
]

while queue:
    y, x = queue.popleft()

    for dy, dx in direction:
        ny = y + dy
        nx = x + dx

        if 0 <= ny < N and 0<= nx < M:
            if board[ny][nx] == 0:
                board[ny][nx] = board[y][x] + 1
                queue.append((ny,nx))

answer = 0

for i in range(N):
    for j in range(M):
        if board[i][j] == 0:
          print(-1)
          exit()
        answer = max(answer, board[i][j])

print(answer - 1)  

# 7569와 비슷한데 더 쉬운 문제
# z축(높이)가 없어짐
# 나머지 알고리즘은 동일