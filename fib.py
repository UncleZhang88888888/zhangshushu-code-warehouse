"""
要求：输出斐波那契数列中的前 20 个数。
Version: 1.0
Author:zhangshushu
"""

def fib(n):
    if n == 0:
        return 0
    elif n==1:
        return 1
    else:
        return  fib(n-1) + fib(n-2)
for i in range(20):
    print(fib(i))

