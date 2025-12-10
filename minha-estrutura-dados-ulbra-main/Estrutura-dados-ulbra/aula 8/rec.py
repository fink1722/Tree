def fat(n):
    if n == 1 or n == 0:
        return 1
    
    else:
        return n * fat(n -1)
    


def mult(x, y):
    if x == 1:
        return y
    if x == 0:
        return 0
    if x > 1:
        return y + mult(x - 1, y)

def fib(n):
    if n == 1 or n == 2:
        return 1
    if n > 2:
        return fib(n-1) + fib(n-2)
    


    
