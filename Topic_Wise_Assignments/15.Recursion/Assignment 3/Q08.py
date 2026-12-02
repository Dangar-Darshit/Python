def length(str1):
    if str1 == "":
        return 0
    return 1 + length(str1.replace(str1[0],"",1))

print(length("coding"))



def length(str2):
    if str2 == "":
        return 0
    return 1 + length(str2[1:])

print(length("coding"))
