import sys

sys.setrecursionlimit(20000)
with open("resources\\input.txt", encoding='utf-8') as file:
# with open("2026\\day05\\resources\\input.txt", encoding='utf-8') as file:
    intructions = [line.strip() for line in file.readlines()][0].split(' ')

    data = {}
    
    def press_button(value, button):
        start = value
        button =button[1:-1]
        if button == "oct":
            value = oct(int(value))[2:]
        elif button == "bksp":
            value = value[:-1]
            if len(value) == 0:
                value = "0"
        elif button[0] == "/":
            number = int(button[1:])
            value = str(int(value)//number)
        elif button[0] == "*":
            number = int(button[1:])
            value = str(int(value)*number)
        elif '->' in button:
            number_to_replace = button.split("->")[0]
            replacer = button.split("->")[1]
            value = value.replace(number_to_replace, replacer)
        else:
            if value == "0":
                value = button
            else:
                value+=button
        if len(value) > 4:
            return start
        return value

    def try_every_button(value):
        if value not in data:
            result = {}
            for button in intructions:
                new_value = press_button(value, button)
                result[button] = new_value
                data[value]=result
                try_every_button(new_value)
        
    try_every_button("0")

    screen = 0
    set=set()
    for result in data:
        for k,v in data[result].items():
            if not v in set:
                screen += int(v)
                set.add(v)
    print(screen)
            


    

