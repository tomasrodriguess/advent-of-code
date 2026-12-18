
import re
# with open("resources\\input.txt", encoding='utf-8') as file:
with open("2026\\day07\\resources\\input.txt", encoding='utf-8') as file:
    instructions = [line.strip() for line in file.readlines()]


    data = {}
    missing_between= {}
    missing_reference={}

    def set_relative_to(target,x,y,ref):
        if target not in data:
            if ref in data:
                data[target] = (data[ref][0]+int(x),data[ref][1]+int(y))
            else:
                missing_reference[target]={
                    'x':x,
                    'y':y,
                    'ref':ref
                }
        else:
            pass

    def find_middle_point(ref1,ref2):
        x= min(ref1[0],ref2[0])+abs(ref1[0]-ref2[0])//2
        y= min(ref1[1],ref2[1])+abs(ref1[1]-ref2[1])//2
        return int(x),int(y)
    
    def set_in_the_middle(target,ref1,ref2):
        if target not in data:
            if ref1 in data and ref2 in data:
                x,y = find_middle_point(data[ref1],data[ref2])
                data[target] = (x,y)
            else:
                missing_between[target]={
                    'ref1':ref1,
                    'ref2':ref2
                }
        else:
            pass


    for instruction in instructions:
        if re.search("[A-Z]+ is between [A-Z]+ and [A-Z]+", instruction):
            match = re.search("([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", instruction)
            target = match.group(1)
            ref1 = match.group(2)
            ref2 =match.group(3)
            set_in_the_middle(target,ref1,ref2)
        elif re.search("[A-Z]+ is \+?(-?\d+),\+?(-?\d+) from [A-Z]+", instruction):
            match = re.search("([A-Z]+) is \+?(-?\d+),\+?(-?\d+) from ([A-Z]+)", instruction)
            target = match.group(1)
            x = match.group(2)
            y = match.group(3)
            ref = match.group(4)
            set_relative_to(target,x,y,ref)

        elif re.search("[A-Z]+ is at \+?(-?\d+),\+?(-?\d+)", instruction):
            match = re.search("([A-Z]+) is at \+?(-?\d+),\+?(-?\d+)", instruction)
            target = match.group(1)
            x = match.group(2)
            y = match.group(3)
            if target not in data:
                data[target] = (int(x),int(y))
print(data)
if 'SHOVEL' in data:
    print(data['SHOVEL'])

else:
    print('REVERSE TREE')

    def find_and_set_missing(target):
        if target in data:
            return data[target]
        elif target in missing_between:
            ref1 = find_and_set_missing(missing_between[target]['ref1'])
            ref2 = find_and_set_missing(missing_between[target]['ref2'])
            x,y = find_middle_point(ref1,ref2)
            data[target] = (x,y)
            return x,y
        elif target in missing_reference:
            ref = find_and_set_missing(missing_reference[target]['ref'])
            data[target] = (ref[0]+int(missing_reference[target]['x']),ref[1]+int(missing_reference[target]['y']))
            return data[target]
        else:
            print(target, ' not found')

    print(find_and_set_missing('SHOVEL'))