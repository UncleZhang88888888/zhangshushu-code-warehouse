"""
找出100到999范围内的水仙花数

Version: 1.0
Author: zhangshushu
"""
for num in range(100,1000):
    high = num //100
    mid = num//10%10
    low = num % 10
    if num == high**3 + mid **3 + low**3:
        print(num)
    

