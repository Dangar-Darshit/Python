students = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
output = {}
for key, value in students.items():
    for name in value:
        if name not in output:
            output[name]=[]
        output[name].append(key)

for key,value in sorted(output.items()):
    print(key,end=":")
    print(",".join(value))    



students = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
output = {}
for key, value in students.items():
    for name in value:
        if name not in output:
            output[name]=key
        else:
            output[name] = output.get(name) + "," + key


for key,value in sorted(output.items()):
    print(f"{key} : {value}")