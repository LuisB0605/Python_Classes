#Fibonacci
# 0 1 1 2 3 5 8 13 21...

def finbonacci(limit):
    a, b = 0, 1
    while a< limit:
        yield a
        a, b = b, a+b

for num in finbonacci(10):
    print(num)