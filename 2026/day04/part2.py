from binascii import Error
from operator import pos


# with open("resources\\input.txt", encoding='utf-8') as file:
with open("2026\\day03\\resources\\input.txt", encoding='utf-8') as file:
    intructions = [line.strip() for line in file.readlines()]
    def compare_padron(instruction, padron):
        for i in range(len(instruction)):
            if instruction[i] == padron[i] or instruction[i] == "?" or padron[i] == "?":
                continue
            else:
                return False
        return True
    
    def validate_padron(instruction, padron):
        size = len(padron)

        for i in range (0,len(instruction),size):
            short = instruction[i:i+len(padron)]
            if not compare_padron(short, padron):
                return False
        return True

    def split_instruction(instruction, size):
        subs = []
        for i in range (0,len(instruction),size):
            subs.append(instruction[i:i+size])
        return subs


    def get_padron_size(instruction):
        for i in range(1,len(instruction)):
            break_j =False
            sub_instructions = split_instruction(instruction, i)
            short = sub_instructions[0].split()[0]
            #caracters de casa sub string
            for j in range(i):
                if break_j:
                    break
                # substring
                for w in range(1,len(sub_instructions)):
                    if j>=len(sub_instructions[w]):
                        continue
                    if not (short[j] == sub_instructions[w][j] or sub_instructions[w][j] == "?" or short[j] == "?"):
                        break_j =True
                        break
                    elif short[j] == "?":
                        short = list(short)
                        short[j] = sub_instructions[w][j]
                        short = ''.join(short)

            if break_j:
                continue

            return i
        return len(instruction)


    total=0
    main_padron = ""
    for instruction in intructions:
        main_padron += instruction
    
    total += get_padron_size(main_padron)

    print(total)
            


    

