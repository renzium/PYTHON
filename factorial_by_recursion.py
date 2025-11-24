def factorial_by_recursion(num):
    
    if num == 1:
        return 1
    else:
        return num * factorial_by_recursion(num - 1 ) 
    

print( factorial_by_recursion(6))
