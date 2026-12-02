def f_d(n):
    if n < 10:
        return n
    
    return f_d(n//10)

print(f_d(5837))