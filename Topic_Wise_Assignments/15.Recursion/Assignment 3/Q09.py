count = 0
def length(str1):
    global count
    if str1 == "":
        return 0
    if str1[0] in "aeiou":
        count += 1
    length(str1.replace(str1[0],"",1))
    return count
print(length("education"))

count2 = 0
def length(str2):
    global count2
    if str2 == "":
        return 0
    if str2[0] in "aeiou":
        count2 += 1
    length(str2[1:])
    return count2

print(length("coding"))