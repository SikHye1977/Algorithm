# [BOJ] 특정한 최단 경로 / Gold 4 / 3h
import sys
import heapq

N, E = map(int, sys.stdin.readline().split())

graph = [[] for _ in range(N + 1)]

for i in range(E):
  a, b, c = map(int, sys.stdin.readline().split())
  graph[a].append((b,c))
  graph[b].append((a,c))

v1, v2 = map(int, sys.stdin.readline().split())

def dijkstra(start):
  distance = [float('inf')] * (N + 1)
  distance[start] = 0

  queue = []
  heapq.heappush(queue, (0,start))

  while queue:
    dist, now = heapq.heappop(queue)

    if distance[now] < dist:
      continue

    for next_node, weight in graph[now]:
      cost = dist + weight

      if cost < distance[next_node]:
        distance[next_node] = cost
        heapq.heappush(queue, (cost, next_node))
  
  return distance

dist_start = dijkstra(1)
dist_v1 = dijkstra(v1)
dist_v2 = dijkstra(v2)

path1 = dist_start[v1] + dist_v1[v2] + dist_v2[N]

path2 = dist_start[v2] + dist_v2[v1] + dist_v1[N]

answer = min(path1, path2)

if answer == float('inf'):
    print(-1)
else:
    print(answer)

# 다익스트라 알고리즘으로 푸는 문제
# 그래프[from]에(to,cost)를 넣는다
# 무방향 그래프이므로 반대도 넣는다.
# 다익스트라를 이용해 1, v1, v2에서 각각 모든 정점까지의 최단 거리를 구한다.
# 필주 정점을 지나는 경로는 아래와 같다
# (1 -> v1 -> v2 -> N, 1 -> v2 -> v1 ->N)
# 각 경로의 구간별 최단 거리를 합산하고, 최솟값을 출력한다.
