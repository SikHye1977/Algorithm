# [BOJ] 내려가기 / Gold 5 / 1h
import sys

N = int(sys.stdin.readline())

max_dp = [0, 0, 0]
min_dp = [0, 0, 0]


for i in range(N):
  a,b,c = map(int, sys.stdin.readline().split())
  new_max_dp = [
    a + max(max_dp[0], max_dp[1]),
    b + max(max_dp[0], max_dp[1], max_dp[2]),
    c + max(max_dp[1], max_dp[2])
  ]

  new_min_dp = [
    a + min(min_dp[0], min_dp[1]),
    b + min(min_dp[0], min_dp[1], min_dp[2]),
    c + min(min_dp[1], min_dp[2])
  ]

  max_dp = new_max_dp
  min_dp = new_min_dp

print(max(max_dp), min(min_dp))

# 생각보다 쉬웠던 문제
# DP로 풀었다.
# 처음에는 매 경우의 수를 반복문으로 따질려고 했는데, 그렇게 안해도 됨
# 리스트 안에서 저런 연산이 가능한 걸 이 문제 풀면서 알았음
# N번 만큼의 반복문 안에서
# 입력값 a, b, c를
# 최대 배열과 최소 배열에 비교하면서 배열을 업데이트 해나감
# 최대 배열의 최댓값, 최소 배열의 최솟값을 출력하면 됨