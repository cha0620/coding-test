#https://school.programmers.co.kr/learn/courses/30/lessons/42577


def solution(phone_book):
    book = set(phone_book)
    for phone in phone_book:
        p = ""
        for c in phone[:-1]:
            p = p + c
            if p in book:
                return False
    return True