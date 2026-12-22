marks = {"HTML":92, "JavaScript":80, "Python":99, "Maths":85, "Git":89}
mark = []


for m in marks.values():
    mark.append(m)

total = sum(mark)
avg = total/len(mark)
highest = max(mark)

print("Total :",total)
print("Average :", avg)
print("Highest :", highest)