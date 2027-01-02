# [BOJ] 트리의 지름 / Gold 4 / 1h
import sys
from collections import deque

n = int(sys.stdin.readline())
tree = [[]for _ in range(n + 1)]

for i in range(n-1):
  parent, child, cost = map(int, sys.stdin.readline().split())
  tree[parent].append((child, cost))
  tree[child].append((parent, cost))

def bfs(start):
  queue = deque()
  queue.append((start, 0))

  max_node = start
  max_dist = 0

  visited = [False] * (n + 1)
  visited[start] = True

  while queue:
    now, dist = queue.popleft()

    if dist > max_dist:
      max_dist = dist
      max_node = now

    for next_node, weight in tree[now]:
      if visited[next_node]:
        continue
      visited[next_node] = True
      next_dist = dist + weight

      queue.append((next_node, next_dist))

  return max_node, max_dist

A, dist_A = bfs(1)
B, dist_B = bfs(A)

print(dist_B)

# 그래프 탐색을 두번 해야한다.
# 1. 루트에서 가장 멀리 떨어진 노드 A 찾기
# 2. 1에서 구한 노드에서 가장 멀리 떨어진 노드 B 찾기
# 3. 둘 사이의 거리를 구하기
# 방향이 없는 그래프이므로 parent -> child, child -> parent 두개를 다 그래프에 넣어야 한다.
# 다익스트라 처럼 그래프를 돌면서
# queue에 시작점을 삽입하고, 반복문을 돌면서 찾는다.
# 무방향 그래프이므로 visited 배열이 필요
# queue를 돌면서, 지금 거리가 max_dist 보다 크다면 최대 거리를 갱신
# 첫번째 bfs로 얻은 노드 A를 bfs의 start로 삽입
# dist_B를 정답으로 출력