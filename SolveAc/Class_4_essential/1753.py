# [BOJ] 최단경로 / Gold 4 / 30m
import sys
import heapq

V, E = map(int, sys.stdin.readline().split())

start = int(sys.stdin.readline())

graph = [[] for _ in range(V + 1)]

for i in range(E):
    u, v, w = map(int, sys.stdin.readline().split())
    graph[u].append((v,w))

def dijkstra(start):
    distance = [float('inf')] * (V + 1)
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

answer = dijkstra(start)

for i in range(1, V+1):
    if answer[i] == float('inf'):
        print("INF")
    else:
        print(answer[i])


# 다익스트라로 푸는 문제.
# 방향이 있으므로 graph[u].append((v,w)) 이렇게만 넣어준다.
# 다익스트라 구현은 1504에서와 동일함
# 이후 정답 출력 할 때 distance 리스트 내부의 원소를 보여주면 된다
# "INF"로 출력 안해서 틀렸었음