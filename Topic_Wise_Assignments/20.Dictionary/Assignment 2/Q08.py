employees = {
    "Aarav": 45000,
    "Priya": 52000,
    "Rohan": 38000,
    "Sneha": 31000,
    "Vikram": 49000,
}
count = 0

for name,salary in employees.items():
    if (salary >= 40000):
        print(name)
        count+=1


print("Count: ",count)