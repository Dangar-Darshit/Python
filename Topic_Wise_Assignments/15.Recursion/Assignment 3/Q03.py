count = 0
def sum_o(n):
    global count
    if n==0:
        print(count)
        return
    if n%2!=0:
        count += n
    sum_o(n-1)

sum_o(7)