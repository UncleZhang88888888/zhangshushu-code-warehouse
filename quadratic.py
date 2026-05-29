import math

def quadratic(a,b,c):
    panbieshi = b*b-4*a*c
    if a==0:
        print('a can not equql 0')
        return #退出函数
    else:
        if panbieshi >0:
            x1=(-b + math.sqrt(panbieshi))/(2*a)
            x2=-(-b - math.sqrt(panbieshi))/(2*a)
            return x1,x2
        elif panbieshi == 0:
             x1=x2=-b/(2*a)
             return x1,x2
        elif panbieshi < 0:
            return
x1,x2 = quadratic(1,4,1) 
print(x1,x2)
        
            



    