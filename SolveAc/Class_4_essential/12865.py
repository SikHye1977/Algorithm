# [BOJ] 평범한 배낭 / Gold 5 / 1h 30m
import sys

N, K = map(int, sys.stdin.readline().split())

dp = [0] * (K + 1)

for i in range(N):
  W, V = map(int, sys.stdin.readline().split())

  for j in range(K, W -1, -1):
    dp[j] = max(dp[j], dp[j - W] + V)
    

print(max(dp))

# DP로 푸는 문제
# dp 배열을 총 무게 + 1만큼 만들어 놓는다
# dp 배열을 무거운 인덱스 부터 낮은 인덱스로 돌면서
# 현재 dp[j] 값과, 전체 무게 - 현재 무게 (넣을 수 있는 곳)의 조합을 확인하면서
# 둘 중 더 큰 값으로 현재 dp 배열을 업데이트 한다.
# 최종적으로 dp의 최댓값을 출력한다.