# https://school.programmers.co.kr/learn/courses/30/lessons/42587

def solution(priorities, location):
    pr = list((x, i) for i, x in enumerate(priorities))
    answer = 1
    flag = False
    for i in range(9,0,-1):
        end = -1
        last = -1
        app = []
        if flag == True:
            break
        for j in pr:
            if i == j[0]:
                last = j[1]
                if j[1] == location:
                    flag = True
                    break
                answer = answer + 1
                end = len(app)
            else:
                app.append(j)
        if last != -1:
            l = next(k for k, t in enumerate(pr) if t[1] == last)
            if len(pr) == l+1:
                pr = app
            else:
                pr = pr[l+1:] + app[:end]
        print(pr)
    return answer

a = solution([2, 1, 3, 2],2)
print(a)