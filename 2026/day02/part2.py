length=6
data = {
    'r':0,
    'o':1,
    'y':2,
    'g':3,
    'b':4,
    'v':5
}



def find_distance_to_next_letter(pos,letter):
    if data[letter] == pos:
        return 6
    distance_relative = data[letter]-pos
    if distance_relative<0:
        return length-pos+data[letter]
    else:
        return distance_relative


def find_total_distance(letters): 
    pos = 0
    distance=0
    for letter in letters:
        distance+=find_distance_to_next_letter(pos,letter)
        pos = data[letter]
    return distance

def rearrange_letters(letters):
    letters = ''.join(sorted(letters, key=lambda x: data[x], reverse=True))
    number_of_r = letters.count('r')
    letter = ['r']*number_of_r + [l for l in letters if l != 'r']
    return ''.join(letter)


with open("resources\\input.txt", encoding='utf-8') as file:
    print(find_total_distance(rearrange_letters(file.read())))


