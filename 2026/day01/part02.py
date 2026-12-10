data ={}

with open("resources/input.txt", encoding='utf-8') as file:
    for line in file:
        line = line.strip()
        if line in data:
            data[line] += 1
        else:
            data[line] = 1

sorted_by_values = list(sorted(data.keys(), key=lambda item: data[item], reverse=False))[:3]
print(int(sorted_by_values[0])*int(sorted_by_values[1])*int(sorted_by_values[2]))