#https://school.programmers.co.kr/learn/courses/30/lessons/42586

def solution(progresses, speeds):
    left = [100 - x for x in progresses]
    date = [(x + y - 1) // y for x, y in zip(left, speeds)]
    answer = []
    idx = 0
    while idx < len(date):
        works = 0
        while date[idx] > 0:
            for i in range(idx, len(date)):
                date[i] = date[i] - 1
        for i in range(idx, len(date)):
            if date[i] <= 0:
                works = works + 1
            else:
                break
        idx = idx + works
        answer.append(works)
        
    return answer
print(solution([95, 90, 99, 99, 80, 99],	[1, 1, 1, 1, 1, 1]))