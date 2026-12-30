# [BOJ] 치킨 배달 / Gold 5 / 1h
import sys

N, M = map(int, sys.stdin.readline().split())

board = []

chicken = []
house = []

for i in range(N):
  line = list(map(int, sys.stdin.readline().split()))
  board.append(line)

for i in range(N):
  for j in range(N):
    if board[i][j] == 2:
      chicken.append((i,j))
    elif board[i][j] == 1:
      house.append((i,j))

def combinations_dfs(arr, r):
    result = []
    path = []

    def dfs(start):
        if len(path) == r:
            result.append(path[:])
            return
        for i in range(start, len(arr)):
            path.append(arr[i])
            dfs(i + 1)
            path.pop()

    dfs(0)
    return result

candidate = (combinations_dfs(chicken, M))
answer = [float('inf')] * len(candidate)

for idx, items in enumerate(candidate):
  dist = 0
  for hx, hy in house:
    min_dist = float('inf')

    for cx, cy in items:
      chicken_dist = abs(hx - cx) + abs(hy - cy)
      if chicken_dist < min_dist:
        min_dist = chicken_dist

    dist += min_dist

  answer[idx] = dist

print(min(answer))


# 백트래?킹으로 풀어야 한다고 적힌 문제
# 문제는 아직 백트래킹이 뭔지 잘 모르겠음
# 먼저 도시의 빈공간, 집, 치킨집을 board에 입력 받고
# 치킨집과 집의 좌표를 각각 배열을 만들어서 따로 저장한다 <<-- 이거 그냥 입력 받을 때 좌표 계산해서 저장하게 만들어도 될 듯
# 최초 입력에 board 크키 N과 조합수 M이 주어지므로
# 저장된 집 좌표 리스트에서 조합 함수를 이용해 M개를 뽑는 경우의 수를 Candidate 리스트에 저장한다.
# Candidate 배열을 돌면서
# 집 좌표와 치킨집 좌표를 이용해 거리를 계산(절댓값)
# 각 집 별로 최소 치킨거리를 구하고
# 그 최소거리를 더해 조합별 최소 치킨거리를 구해 정답 리스트에 저장
# 정답 리스트의 최솟값을 출력한다.