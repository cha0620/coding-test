#https://school.programmers.co.kr/learn/courses/30/lessons/12909

def solution(s):
    answer = True
    open_count = 0
    for char in s:
      if char == ")":
        open_count = open_count - 1
        if open_count == -1:
          answer = False
          break
      else:
        open_count = open_count + 1
    if answer == True and open_count != 0:
      answer = False

    return answer