
# with open("resources\\input.txt", encoding='utf-8') as file:
with open("2026\\day05\\resources\\input.txt", encoding='utf-8') as file:
    intructions = [line.strip() for line in file.readlines()][0].split(' ')
    print(intructions)
    
    def press_button(value, button):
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
        return value

    def press_three_buttons(instructions):
        value = "0"
        for button in instructions:
            value = press_button(value, button)
        return value

    set = set()
    for i in range(len(intructions)):
        for j in range(len(intructions)):
            for k in range(len(intructions)):
                set.add(press_three_buttons([intructions[i], intructions[j], intructions[k]])) 
    screen=0
    for value in set:
        screen += int(value)

    print(screen)
            


    

