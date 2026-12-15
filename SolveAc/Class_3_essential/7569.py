# [BOJ] 토마토 / Gold 5 / 2h
import sys
from collections import deque

M,N,H = map(int, sys.stdin.readline().split())

#[높이][세로][가로]
board =[[[0 for _ in range(M)]for _ in range(N)]for _ in range(H)]

queue = deque()

for i in range(H):
  for j in range(N):
    line = list(map(int, sys.stdin.readline().split()))
    board[i][j] = line

    for k in range(M):
      if board[i][j][k] == 1:
        queue.append((i,j,k))


directions = [
  (0, 0, 1),
  (0, 0, -1),
  (0, 1, 0),
  (0, -1, 0),
  (1, 0, 0),
  (-1, 0, 0)
]

while queue:
  z, y, x = queue.popleft()

  for dz, dy, dx in directions:
    nz = z + dz
    ny = y + dy
    nx = x + dx

    if 0 <= nz < H and 0 <= ny < N and 0 <= nx < M:
      if board[nz][ny][nx] == 0:
        board[nz][ny][nx] = board[z][y][x] + 1
        queue.append((nz, ny, nx))

answer = 0

for i in range(H):
  for j in range(N):
    for k in range(M):
      if board[i][j][k] == 0:
        print(-1)
        sys.exit()
      answer = max(answer, board[i][j][k])

print(answer - 1)

# 그리드그래프? 로 푸는 문제
# 입력 board를 만들어서 최초 토마토 배열을 입력 받음
# 입력 받으면서 익은 토마토의 좌표를 deque에 미리 저장
# 토마토가 익을 수 있는 방향을 directions로 정의
# deque를 돌면서, 익은 토마토가 있는 좌표에서 directions로 뻗어나가며 토마토를 익힘
# 단순히 1로 만드는게 아니라, 날짜수를 세기 위해 1씩 더함
# deque를 다 돌고 나서도 0이 있으면 -1을 반환
# 아니면 최댓값 -1을 정답으로 출력