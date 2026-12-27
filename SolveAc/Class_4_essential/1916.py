# [BOJ] 최소비용 구하기 / Gold 5 / 30m
import sys
import heapq

N = int(sys.stdin.readline())
M = int(sys.stdin.readline())

graph = [[] for _ in range(N + 1)]

for i in range(M):
  a, b, c = map(int, sys.stdin.readline().split())
  graph[a].append((b, c))

def dijkstra(start):
  distance = [float('inf')] * (N + 1)
  distance[start] = 0

  queue = []
  heapq.heappush(queue, (0, start))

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

start, end = map(int, sys.stdin.readline().split())

cost = dijkstra(start)

print(cost[end])

# 다익스트라로 푸는 문제
# 알고리즘 자체는 동일하다
# 입력에 출발, 도착점이 주어지므로
# dijkstra(start) 해서 나온 결과 list를 이용해
# list[end]로 도착점 까지 최단 거리를 출력하게 만들면 된다.