def msg(n):
    if n==0:
        return

    print("Hello")
    msg(n-1)

msg(3)