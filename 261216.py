#https://school.programmers.co.kr/learn/courses/30/lessons/42584

def solution(prices):
    answer = [0 for i in range(len(prices))]
    for idx in range(len(prices)):
        for idx2 in range(idx+1,len(prices)):
            answer[idx] = answer[idx] + 1
            if prices[idx] > prices[idx2]:
                break
    return answer