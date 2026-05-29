for num in range(2, 101):
   
    for i in range(2, num+1):
        if num % i == 0 and (num!=i or i!=1):
           break
        print(num)
            
        
        
        
            
            
