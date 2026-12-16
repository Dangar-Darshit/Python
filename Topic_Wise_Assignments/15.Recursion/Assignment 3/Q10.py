def check_palindrome(n):
    if len(n) <= 1:
        return True
    if n[0] == n[-1]:
        return check_palindrome(n[1:-1])
    return False
print(check_palindrome("racecar"))