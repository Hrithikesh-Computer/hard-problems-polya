def brute(prices: list[int], operations: list[list[int]]) -> list[int]:
    a = prices[:]
    answers: list[int] = []
    for operation in operations:
        if operation[0] == 1:
            _, left, right, value = operation
            for i in range(left - 1, right):
                a[i] = min(a[i], value)
        else:
            _, left, money = operation
            count = 0
            for i in range(left - 1, len(a)):
                if money >= a[i]:
                    money -= a[i]
                    count += 1
            answers.append(count)
    return answers
