# [BOJ] 가장 가까운 세 사람의 심리적 거리/ silver 1 / 1h 30m
import sys

N = int(input())

for i in range(N):
  M = int(input())
  MBTI = list(map(str, sys.stdin.readline().split()))

  if M>=33:
    print(0)
    continue

  diff = []

  for j in range(M - 1):
    for k in range(j + 1, M):
      for l in range(k + 1, M):
        distance = (
          sum(c1 != c2 for c1, c2 in zip(MBTI[j], MBTI[k])) 
          + sum(c1 != c2 for c1, c2 in zip(MBTI[j], MBTI[l])) 
          + sum(c1 != c2 for c1, c2 in zip(MBTI[k], MBTI[l])))
        diff.append(distance)

  print(min(diff))

# 두 문자열의 차이를 구할 땐 zip을 사용한다.
# 3중 for 문을 사용해서 시간 초과가 났었음
# MBTI 조합은 16개뿐이기 때문에, 33명이 넘어가면 같은 MBTI가 최소 3개 존재함 => 정답은 0
# 이 조건을 넣어서 입력 MBTI수가 33 미만일 때만 실행되게 한다