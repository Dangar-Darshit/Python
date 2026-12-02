def check(n,t):
    if n<10:
        if n%10 == t:
            print(True)
        else:
            print(False)
        return
    
    
    check(n//10, t)

check(4826, 8)