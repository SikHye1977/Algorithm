# [BOJ] 적록색약 / Gold 5 / 1h
import sys
from collections import deque

N = int(sys.stdin.readline())

board = [[0 for _ in range(N)]for _ in range(N)]

for i in range(N):
  # split() 말고 strip을 써야한다.
  line = list(map(str, sys.stdin.readline().strip()))
  board[i] = line

directions = [
  (0,1),
  (0,-1),
  (1,0),
  (-1,0)
]

def bfs(board):
  section = [[0 for _ in range(N)]for _ in range(N)]
  queue = deque()
  count = 0

  for i in range(N):
    for j in range(N):
      if section[i][j] == 0:
        count += 1
        section[i][j] = count
        queue.append((i,j))

        while queue:
          y, x = queue.popleft()

          for dy, dx in directions:
            ny = dy + y
            nx = dx + x

            if 0 <= ny < N and 0 <= nx < N:
              if board[y][x] == board[ny][nx] and section[ny][nx] == 0:
                section[ny][nx] = count
                queue.append((ny,nx))

  return count

count_normal = bfs(board)

for i in range(N):
  for j in range(N):
    if board[i][j] == 'G':
      board[i][j] = 'R'

count_blind = bfs(board)

print(count_normal, count_blind)

# BFS를 여러번 돌려야 하는 문제
# 반복문 안에 BFS가 들어간다. (BFS랑 반복문도 따로 구현하는게 나았을지는 모르겠다)
# 원본 RGB 비교를 위해 board를 만들고, 영역을 체크하기 위해 section을 만들었다.
# 방문하지 않은 지점 (section == 0)에서부터 BFS를 시작해서, 한 구역을 하나의 값으로 채운다.
# BFS가 끝나면 다시 반복문으로 돌아와 section에서 방문하지 않은 구역을 찾는다.
# 그 구역의 시작점을 queue에 넣고, count를 1 증가시켜서 BFS를 돈다
#
# 색약의 경우 R과 G가 똑같이 보이므로, board의 G를 모두 R로 바꿔준 다음
# 똑같이 BFS 돌리면 된다.
# 
# 아래는 BFS 함수로 만들기 전 코드
#
# queue = deque()

# directions = [
#   (0,1),
#   (0,-1),
#   (1,0),
#   (-1,0)
# ]

# count_normal = 0

# for i in range(N):
#   for j in range(N):
#     if section[i][j] == 0:
#       count_normal += 1
#       section[i][j] = count_normal
#       queue.append((i,j))

#       while queue:
#         y, x = queue.popleft()

#         for dy, dx in directions:
#           ny = dy + y
#           nx = dx + x

#           if 0 <= ny < N and 0 <= nx < N:
#             if board[y][x] == board[ny][nx] and section[ny][nx] == 0:
#               section[ny][nx] = count_normal
#               queue.append((ny,nx))

# print(count_normal)

# for i in range(N):
#   for j in range(N):
#     if board[i][j] == 'G':
#       board[i][j] = 'R'

# section = [[0 for _ in range(N)] for _ in range(N)]
# count_blind = 0

# for i in range(N):
#   for j in range(N):
#     if section[i][j] == 0:
#       count_blind += 1
#       section[i][j] = count_blind
#       queue.append((i,j))

#       while queue:
#         y, x = queue.popleft()

#         for dy, dx in directions:
#           ny = dy + y
#           nx = dx + x

#           if 0 <= ny < N and 0 <= nx < N:
#             if board[y][x] == board[ny][nx] and section[ny][nx] == 0:
#               section[ny][nx] = count_blind
#               queue.append((ny,nx))

# print(count_blind)