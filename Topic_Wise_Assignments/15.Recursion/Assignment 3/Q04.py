def count(n,t):
    if n==0:
        return 0
    digit = n%10
    if t == digit:
        return 1+count(n//10,t)
    return count(n//10,t)

print(count(52525,5))