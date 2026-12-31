# [BOJ] 파이프 옮기기 1 / Gold 5 / 1h
import sys
from collections import deque

N = int(sys.stdin.readline())

board = []

for i in range(N):
  line = list(map(int, sys.stdin.readline().split()))
  board.append(line)

# status of pipe
# 0 = horizon
# 1 = verfical
# 2 = diagonal

direction_horizon = [
  (0, 1, 0),
  (1, 1, 2)
]

direction_vertical =[
  (1, 0, 1),
  (1, 1, 2)
]

direction_diagonal =[
  (0, 1, 0),
  (1, 0, 1),
  (1, 1, 2)
]

directions = [
  direction_horizon,
  direction_vertical,
  direction_diagonal
]

dp = [[[0] * 3 for _ in range(N)]for _ in range(N)]

dp [0][1][0] = 1

for y in range(N):
  for x in range(N):
    for status in range(3):
      if dp[y][x][status] == 0:
        continue

      for dy, dx, new_status in directions[status]:
        ny = y + dy
        nx = x + dx

        if ny >= N or nx >= N:
          continue
        if board[ny][nx] == 1:
          continue
        if new_status == 2:
          if board[ny - 1][nx] == 1 or board[ny][nx - 1] == 1:
            continue

        dp[ny][nx][new_status] += dp[y][x][status]

print(sum(dp[N-1][N-1]))

# BFS로 풀면 시간 초과가 뜬다
# DP로 풀어야 함
# y,x, 상태(가로 세로 대각선)을 저장할 수 있는 DP 배열을 만든다
# dp[y][x][status]는 status방향으로 도착하는 방법의 수를 저장한다.
# 갱신되는 dp[ny][nx]는 이전 dp[y][x][status]의 합으로 갱신된다.
# 아래는 시간초과난 BFS 코드
# queue = deque()

# queue.append((0,1,status))

# count = 0

# while queue:
#   y, x, status = queue.popleft()

#   if y == N - 1 and x == N - 1:
#     count += 1
#     continue

#   for dy, dx, new_status in directions[status]:
#     ny = y + dy
#     nx = x + dx

#     if ny >= N or nx >= N:
#       continue

#     if board[ny][nx] == 1:
#       continue

#     if new_status == 2:
#       if board[ny - 1][nx] == 1 or board[ny][nx - 1]:
#         continue

#     queue.append((ny, nx, new_status))

# print(count)