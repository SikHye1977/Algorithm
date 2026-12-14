# [BOJ] A → B / silver 2 / 1h 30m
import sys
from collections import deque

A, B = map(int, sys.stdin.readline().split())

queue = deque([(A, 0)])
answer = -1

while queue:
  current, count = queue.popleft()

  if current == B:
    answer = count + 1
    break

  for next in (current * 2, current * 10 + 1):
    if next <= B:
      queue.append((next, count + 1))

print(answer)

# 그래프를 사용하는 문제
# 처음에 DFS로 풀려고 했는데 너무 복잡해져서 BFS로 풀었음
# 문제 설명대로 좌측에 *2, 우측에 *10 + 1을 해서 leaf를 생성
# B가 나올때까지 반복하면서 최소 횟수를 찾음