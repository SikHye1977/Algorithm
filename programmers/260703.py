# [프로그래머스] 두 원 사이의 정수 쌍 / Lv.2 / 1h
import math

def solution(r1, r2):
    count = 0
    
    for i in range(1, r2 + 1):
        max_y = math.floor(math.sqrt(r2**2 - i**2))
        
        if(i < r1):
            min_y = math.ceil(math.sqrt(r1**2 - i**2))
        else:
            min_y = 0
        
        count += max_y - min_y  + 1
        
    answer = count * 4
    return answer

# 원 방정식과 피타고라스 정리를 활용하는 문제

# 1사분면을 기준으로 점들은 구한뒤, 4배 해주면 4개의 사분면에서 가능한 점들의 총 합을 구할 수 있다.
# i를 1씩 증가시키면서
# 특정 i에서 가능한 최대 y값과 최소 y값을 피타고라스 정리를 이용해서 찾는다
# 해당 i에서 조건을 만족하는 정수 개수는 max_y - min_y + 1이다.