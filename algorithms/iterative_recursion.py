def iterative_factorial(n):
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def iterative_power(base, n):
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= base

    return result


x = iterative_factorial(1000)
print(x)

x = iterative_power(1000, 2)
print(x)
