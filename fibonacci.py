def fibonacci(n):
    seq = []
    a, b = 0, 1
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq

if __name__ == '__main__':
    count = int(input('How many Fibonacci numbers? '))
    print(fibonacci(count))
